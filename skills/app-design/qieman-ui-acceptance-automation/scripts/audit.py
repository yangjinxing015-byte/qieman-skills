"""Evidence-first UI audit of already deployed QA browser states and Figma screenshots.
Visual review is style-only: ignore copy and image-content differences.
"""
from __future__ import annotations
import hashlib
import json
import re
import os
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image, ImageDraw, ImageOps


def stable_id(*parts):
    return hashlib.sha1('|'.join(str(x or '') for x in parts).encode()).hexdigest()[:12]


def config_path(value, root):
    p = Path(value or '')
    return p if p.is_absolute() else Path(root) / p


def safe_prefix(url, frontend):
    try:
        u = urlsplit(url)
        origin = u.scheme + '://' + u.netloc
        if u.scheme not in ('http', 'https') or origin not in frontend.get('allowed_origins', []):
            return False
        prefixes = frontend.get('include_path_prefixes') or []
        return not prefixes or any(u.path == p or u.path.startswith(p.rstrip('/') + '/') for p in prefixes)
    except Exception:
        return False


def screenshot_compare(design_path, actual_path, annotation_path, tolerance=36):
    """Compares like-aspect screenshots; does NOT confer severity or pass/fail."""
    if not design_path or not actual_path or not Path(design_path).is_file() or not Path(actual_path).is_file():
        return {'status': 'not_comparable', 'reason': 'missing screenshot'}
    with Image.open(design_path) as src, Image.open(actual_path) as dst:
        a = src.convert('RGB'); b = dst.convert('RGB')
        aspect_a = a.width / max(a.height, 1)
        aspect_b = b.width / max(b.height, 1)
        if abs(aspect_a / aspect_b - 1) > .12:
            return {'status':'not_comparable', 'reason':'aspect ratio mismatch', 'figma_size':list(a.size), 'frontend_size':list(b.size)}
        # Normalize to same raster size for pixel comparison; only if aspect is compatible.
        w, h = b.size
        if max(w,h) > 2000:
            shrink = 2000/max(w,h)
            w, h = max(1,round(w*shrink)), max(1,round(h*shrink))
        a = ImageOps.fit(a, (w,h), method=Image.Resampling.BILINEAR)
        b = ImageOps.fit(b, (w,h), method=Image.Resampling.BILINEAR)
        px_a, px_b = a.load(), b.load()
        # sample no more than ~0.5 million pixels; retain candidate region via coarse tiles.
        step=max(1,int((w*h/450_000)**.5))
        hits=0; count=0; grid=24
        occupied=set()
        for y in range(0,h,step):
            for x in range(0,w,step):
                count+=1
                if max(abs(q-p) for p,q in zip(px_a[x,y], px_b[x,y])) > tolerance:
                    hits+=1
                    occupied.add((x//grid, y//grid))
        ratio=round(hits/max(count,1),4)
        if occupied:
            Path(annotation_path).parent.mkdir(parents=True,exist_ok=True)
            ann = b.copy()
            d=ImageDraw.Draw(ann, 'RGBA')
            for gx,gy in occupied:
                x,y=gx*grid,gy*grid
                d.rectangle((x,y,min(w-1,x+grid),min(h-1,y+grid)), fill=(235,75,57,42),outline=(235,75,57,210),width=1)
            ann.save(annotation_path)
        return {'status':'compared','different_pixel_ratio':ratio,'compared_size':[w,h],
                'annotation_path':str(Path(annotation_path).resolve()) if occupied else None,
                'remark':'Candidate only. Rendering, fonts and state variations can create false positives.'}


def _strip(s):
    return re.sub(r'\s+', '', s or '').strip()


def detect_missing_copy(frame, state, min_length=4, ignore_patterns=None):
    """Helper only. Do not file visual issues from copy diffs."""
    hay = _strip(state.get('visible_text', ''))
    ignored = [re.compile(p) for p in (ignore_patterns or [])]
    missing=[]
    seen=set()
    for s in frame.get('texts') or []:
        s=_strip(s)
        if s in seen or len(s)<min_length or any(p.search(s) for p in ignored):continue
        seen.add(s)
        if s not in hay:missing.append(s)
    return missing[:16]


def _one_issue(category, priority, title, item, *, actual, expected, status='new', evidence='', viewport='', theme='', screenshot='', annotation='', actions=None):
    route = (urlsplit(item.get('frontend_url') or '').path or '/')
    fingerprint=stable_id(category, route, item.get('state_id',''), title, expected)
    return {'issue_id':'QA-'+fingerprint.upper(), 'fingerprint':fingerprint,
            'category':category,'priority':priority,'title':title,'actual':actual,'expected':expected,
            'status':status,'evidence':evidence,'figma_url':item.get('figma_url',''),
            'frame_key':item.get('frame_key',''),'frame_id':item.get('frame_id',''),
            'frontend_url':item.get('frontend_url',''),'state_id':item.get('state_id',''),
            'viewport':viewport,'theme':theme,'screenshot':screenshot or item.get('frontend_screenshot',''),
            'annotation_path':annotation or '','replay_actions':actions if actions is not None else item.get('replay_actions',[]),
            'occurrences':[]}


def _browser_capture(row, profiles, themes, frontend, output, dark_strategy='color-scheme'):
    """Replays only crawler-approved safe actions; performs no new exploratory interaction."""
    from playwright.sync_api import sync_playwright
    results=[]
    entry=row.get('entry_url') or row.get('frontend_url')
    actions=row.get('replay_actions') or []
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=bool(frontend.get('headless',True)))
        try:
            for vp in profiles:
                for theme in themes:
                    opts={'viewport':{'width':int(vp['width']),'height':int(vp['height'])},
                          'color_scheme':theme, 'service_workers':'block',
                          'ignore_https_errors':bool(frontend.get('ignore_https_errors',False))}
                    storage=frontend.get('storage_state')
                    if storage and Path(storage).is_file():opts['storage_state']=str(storage)
                    ctx=browser.new_context(**opts)
                    if frontend.get('block_mutations',True):
                        ctx.route('**/*',lambda r: r.abort() if r.request.method.upper() in {'POST','PUT','PATCH','DELETE'} else r.continue_())
                    page=ctx.new_page()
                    key=stable_id(row['frame_key'], row['state_id'], vp['name'], theme)
                    fp=Path(output)/'screenshots'/'acceptance'/f'{key}.png'
                    fp.parent.mkdir(parents=True, exist_ok=True)
                    rec={'viewport':vp['name'],'width':int(vp['width']),'height':int(vp['height']),
                         'theme':theme,'status':'not_covered','screenshot_path':'','error':'', 'actual_url':''}
                    try:
                        # Re-login if configured and no authenticated storage state.
                        login = frontend.get('login') or {}
                        if login.get('url') and not storage:
                            lp=ctx.new_page()
                            try:
                                username=os.getenv(login.get('username_env','TEST_USERNAME'))
                                password=os.getenv(login.get('password_env','TEST_PASSWORD'))
                                if not username or not password:raise RuntimeError('QA login credentials missing')
                                lp.goto(login['url'], wait_until='domcontentloaded', timeout=20000)
                                lp.locator(login.get('username_selector','input[name=username]')).fill(username)
                                lp.locator(login.get('password_selector','input[type=password]')).fill(password)
                                lp.locator(login.get('submit_selector','button[type=submit]')).click(timeout=7000)
                                lp.wait_for_timeout(500)
                            finally:lp.close()
                        page.goto(entry, wait_until='domcontentloaded',timeout=int(frontend.get('navigation_timeout_ms',18000)))
                        page.wait_for_timeout(int(frontend.get('settle_ms',550)))
                        for a in actions:
                            if a.get('selector'):
                                # The replay set is sourced from SAFE frontend crawler only.
                                page.locator(a['selector']).first.click(timeout=5000,no_wait_after=True)
                                page.wait_for_timeout(int(frontend.get('settle_ms',550)))
                        rec['actual_url']=page.url
                        if not safe_prefix(page.url, frontend):
                            raise RuntimeError('Out-of-scope redirect: '+page.url)
                        metrics=page.evaluate('''() => ({scrollWidth:document.documentElement.scrollWidth, innerWidth:innerWidth,
                            text:(document.body?.innerText||'').slice(0,16000),
                            title:document.title,
                            darkMedia:matchMedia('(prefers-color-scheme: dark)').matches})''')
                        rec['scroll_overflow_px']=max(0,metrics['scrollWidth']-metrics['innerWidth'])
                        rec['visible_text']=metrics['text'];rec['page_title']=metrics['title']
                        rec['dark_media']=metrics['darkMedia']
                        page.screenshot(path=str(fp),full_page=False,animations='disabled',timeout=15000)
                        rec['screenshot_path']=str(fp.resolve())
                        rec['status']='captured'
                    except Exception as e:
                        rec['status']='error';rec['error']=str(e)[:500]
                    results.append(rec)
                    ctx.close()
        finally: browser.close()
    return results


def issue_dedup(issues, known):
    index={}
    for item in issues:
        key=item['fingerprint']
        env={'viewport':item.get('viewport',''), 'theme':item.get('theme',''),
             'state_id':item.get('state_id',''),'screenshot':item.get('screenshot',''),
             'annotation_path':item.get('annotation_path','')}
        if key in index:
            index[key]['occurrences'].append(env)
        else:
            item['occurrences']=[env];index[key]=item
    entries=known.get('issues') or []
    for issue in index.values():
        for prev in entries:
            if (prev.get('fingerprint') and prev['fingerprint']==issue['fingerprint']) or (prev.get('match_text') and prev['match_text'] in issue['title']):
                issue['status']='known_existing';issue['known_issue_ref']=prev.get('id','')
                break
    return list(index.values())


def audit(mapping, figma, frontend_states, cfg, out, root, *, demo=False):
    opt=cfg.get('acceptance',{})
    visual=opt.get('visual',{})
    rules_path=config_path(visual.get('tolerance_file','rules/visual-tolerance.json'),root)
    if not rules_path.exists():rules_path=Path(root)/'rules/visual-tolerance.json'
    rules=json.loads(rules_path.read_text(encoding='utf-8'))
    known_path=config_path(opt.get('known_issues_file','rules/known-issues.json'),root)
    if not known_path.exists():known_path=Path(root)/'rules/known-issues.json'
    known=json.loads(known_path.read_text(encoding='utf-8'))
    frame_lookup={f.get('frame_key'):f for f in figma.get('frames',[])}
    state_lookup={s.get('state_id'):s for s in frontend_states.get('states',[])}
    issues=[]; captures=[]; gaps=[]
    profiles=opt.get('viewport_profiles') or [{'name':'app-375','width':375,'height':812}]
    themes=opt.get('themes') or ['light']
    anchor=visual.get('reference_viewport') or profiles[0]['name']
    for item in mapping[:int(opt.get('max_audit_states',180))]:
        if not item.get('frontend_url') or item.get('status') not in {'auto_matched','needs_review'}:
            gaps.append({'frame_key':item.get('frame_key'),'reason':'unmatched or missing real frontend URL'})
            continue
        frame=frame_lookup.get(item.get('frame_key')) or {}
        state=state_lookup.get(item.get('state_id')) or {}
        # Even needs_review may be compared but conclusions remain provisional.
        is_tentative = item.get('status') != 'auto_matched'
        # 只核样式。设计假数据/占位图与实现真实文案、真实图片的差异不记问题。
        if demo:
            recs=[{'viewport':anchor,'theme':'light','status':'captured',
                   'screenshot_path':state.get('screenshot_path'),'visible_text':state.get('visible_text',''),
                   'scroll_overflow_px':0,'actual_url':state.get('url')}]
            gaps.append({'frame_key':item.get('frame_key'),'reason':'demo fixtures: browser interaction, dark mode and responsive were not tested'})
        else:
            # Profile count = budget, browser replays are isolated per state.
            try:
                recs=_browser_capture(item,profiles,themes,cfg.get('frontend',{}),out,opt.get('dark_mode_strategy','color-scheme'))
            except Exception as e:
                recs=[];gaps.append({'frame_key':item.get('frame_key'),'reason':'Browser QA unavailable: '+str(e)[:220]})
        for rec in recs:
            cap={'frame_key':item['frame_key'],'state_id':item.get('state_id'),**rec}
            captures.append(cap)
            profile=rec.get('viewport','');theme=rec.get('theme','')
            if rec['status']!='captured':
                issues.append(_one_issue('interaction_replay','P1','已发现的安全交互状态无法重放',item,
                    actual=rec.get('error','replay failed'),expected='测试页面可访问且已发现交互路径可重放',
                    status='needs_review' if is_tentative else 'new', evidence='Playwright 运行失败',viewport=profile,theme=theme))
                continue
            if rec.get('scroll_overflow_px',0)>6:
                issues.append(_one_issue('responsive','P2','页面发生水平溢出',item,
                    actual=f"页面超出可视宽度 {rec['scroll_overflow_px']} px",
                    expected='页面不发生非预期的横向溢出', status='needs_review' if is_tentative else 'new',
                    evidence='DOM documentElement.scrollWidth - innerWidth',viewport=profile,theme=theme,
                    screenshot=rec.get('screenshot_path','')))
            # Only compare to available baseline in reference viewport and light mode;
            # a dark Figma frame must be supplied separately to compare dark screenshot.
            if theme=='light' and profile==anchor:
                ann=Path(out)/'screenshots'/'annotations'/(stable_id(item['frame_key'],item.get('state_id'),'pixel')+'.png')
                comparison=screenshot_compare(frame.get('screenshot_path'),rec.get('screenshot_path'),ann,
                    int(visual.get('pixel_channel_tolerance', rules.get('screenshot_candidate_channel_tolerance', rules.get('pixel_channel_tolerance',36)))))
                cap['image_comparison']=comparison
                cap['parameter_tolerance_px']=int(rules.get('parameter_tolerance_px',0))
                if comparison.get('status')=='compared' and comparison['different_pixel_ratio'] > float(visual.get('max_pixel_difference_ratio', rules.get('screenshot_candidate_difference_ratio', rules.get('max_pixel_difference_ratio',.18)))):
                    issues.append(_one_issue('visual_diff','P3','设计稿与前端截图差异较大（待视觉确认）',item,
                        actual=f"差异像素采样比 {comparison['different_pixel_ratio']:.1%}",
                        expected='相同视口与页面状态的版式、内容、组件应符合设计稿',
                        status='needs_review',evidence='像素差异为候选，未校验渲染环境一致性；不能直接当作缺陷',
                        viewport=profile,theme=theme,screenshot=rec.get('screenshot_path',''),
                        annotation=comparison.get('annotation_path','')))
                elif comparison.get('status')=='compared':
                    gaps.append({'frame_key':item.get('frame_key'), 'reason':'Screenshot similarity is not a V01–V10 pass. Exact Figma parameter and token match is still required; parameter_tolerance_px=0.'})
                else:
                    gaps.append({'frame_key':item.get('frame_key'), 'reason':'Visual baseline not comparable: '+comparison.get('reason','unknown')})
            elif theme=='dark':
                gaps.append({'frame_key':item.get('frame_key'),'reason':'Dark mode captured (CSS prefers-color-scheme only); no dark Figma baseline asserted'})
    if len(mapping)>len(mapping[:int(opt.get('max_audit_states',180))]):
        gaps.append({'frame_key':'*','reason':'max_audit_states limit exceeded; remaining rows not audited'})
    for m in mapping:
        if m.get('status') in ('needs_review','unmatched'):
            gaps.append({'frame_key':m.get('frame_key'), 'reason':'Mapping status: '+m.get('status','')})
    return {'issues':issue_dedup(issues,known),'captures':captures,'gaps':gaps,
            'coverage':{'mapped_count':sum(1 for x in mapping if x.get('state_id')),
                        'auto_candidate_count':sum(1 for x in mapping if x.get('status')=='auto_matched'),
                        'needs_review_count':sum(1 for x in mapping if x.get('status')=='needs_review'),
                        'unmatched_count':sum(1 for x in mapping if x.get('status')=='unmatched'),
                        'checked_browser_states':sum(x.get('status')=='captured' for x in captures),
                        'browser_capture_failures':sum(x.get('status')!='captured' for x in captures),
                        'demo':demo},'rules_metadata':rules}
