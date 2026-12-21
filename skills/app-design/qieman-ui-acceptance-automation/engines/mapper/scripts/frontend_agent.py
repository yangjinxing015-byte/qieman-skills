"""Agent A: bounded, read-only-ish frontend state explorer.

IMPORTANT: browser agents cannot infer unreachable routes. It never submits forms,
modifies app data intentionally, or clicks unsafe action labels.
"""
from __future__ import annotations
import re
import os
from pathlib import Path
from collections import deque
from urllib.parse import urlsplit, urljoin, urldefrag
from common import fingerprint, filename, safe_url

# Conservative allowlist for buttons. Navigation anchors are independently checked.
SAFE_ACTION_RE = re.compile(r'(查看|详情|展开|收起|更多|说明|介绍|了解|切换|筛选|选项|记录|明细|报表|报告|Tab|more|detail|view|expand|collapse|info|open|filter|history|overview|settings|预览|分析|规划|账户|策略|菜单|下一步|返回)', re.I)
DANGEROUS_RE = re.compile(r'(确认|提交|购买|付款|支付|卖出|赎回|买入|充值|提现|转账|转出|删除|移除|注销|重置|退出登录|注销账户|撤销|发券|兑换|发送|订阅|同意|拒绝|授权|sign\s?out|log\s?out|submit|confirm|delete|remove|buy|sell|transfer|withdraw|redeem|purchase|subscribe|save|update|create|edit|authorize|cancel order)', re.I)
ROUTE_PATH_RE = re.compile(r'(?:\bpath\s*:\s*|\bpath\s*=\s*)["\'](/[^"\'\n\r]{0,180})["\']')
EXCLUDED_DIRS = {'node_modules', '.git', '.next', 'dist', 'build', 'out', 'coverage', 'vendor', '.venv'}

JS_SNAPSHOT = r'''() => {
 const visible = el => { const r=el.getBoundingClientRect(); const st=getComputedStyle(el); return r.width>0 && r.height>0 && st.visibility!=='hidden' && st.display!=='none' && !el.closest('[aria-hidden="true"]'); };
 const getSel = el => {
   if(el.id && /^[a-zA-Z][\w-]*$/.test(el.id)) return '#'+el.id;
   if(el.getAttribute('data-testid')) {const v=el.getAttribute('data-testid');if(!v.includes('"'))return `[data-testid="${v}"]`;}
   const steps=[];let p=el;
   while(p && p.nodeType===1 && steps.length<9) {
    let s=p.tagName.toLowerCase();
    if(p.id && /^[a-zA-Z][\w-]*$/.test(p.id)) {steps.unshift('#'+p.id);break;}
    let k=1;let prev=p.previousElementSibling;
    while(prev){if(prev.tagName===p.tagName)k++;prev=prev.previousElementSibling;}
    s+=`:nth-of-type(${k})`;steps.unshift(s);p=p.parentElement;
   }
   return steps.join(' > ');
 };
 const interactive = [...document.querySelectorAll('a[href],button,[role="tab"],[role="button"],summary')].filter(visible).slice(0,250).map(el=>({
   tag:el.tagName.toLowerCase(), role:el.getAttribute('role')||'',
   text:(el.innerText||el.getAttribute('aria-label')||el.getAttribute('title')||'').trim().slice(0,100),
   selector:getSel(el), href:el.getAttribute('href'),
   type:el.getAttribute('type')||'', disabled:!!el.disabled || el.getAttribute('aria-disabled')==='true'
 }));
 const text=(document.body?.innerText||'').replace(/\s+/g,' ').slice(0,14000);
 return { title:document.title||'', heading:[...document.querySelectorAll('h1,h2,h3')].filter(visible).map(e=>e.innerText.trim()).slice(0,20),
          text, interactive, url:location.href };
}'''


def _path_permitted(url, cfg):
    if not safe_url(url):
        return False
    p = urlsplit(url)
    allowed = cfg.get('allowed_origins') or []
    origin = f'{p.scheme}://{p.netloc}'
    if allowed and origin not in allowed:
        return False
    prefixes = cfg.get('include_path_prefixes') or []
    path = p.path or '/'
    if prefixes and not any(path == pre or path.startswith(pre.rstrip('/') + '/') for pre in prefixes):
        return False
    bad = cfg.get('exclude_url_patterns') or []
    if any(re.search(b, url, re.I) for b in bad):
        return False
    if DANGEROUS_RE.search((p.path + '?' + p.query).split('#')[0]):
        return False
    return True


def discover_repo_routes(cfg):
    root = cfg.get('repo_path')
    if not root or not Path(root).is_dir():
        return {'candidate_urls': [], 'unresolved_routes': [], 'scanned_files': 0}
    root = Path(root).resolve()
    urls = []
    unresolved = []
    count = 0
    for f in root.rglob('*'):
        if any(part in EXCLUDED_DIRS for part in f.relative_to(root).parts):
            continue
        if f.suffix not in ('.js', '.jsx', '.ts', '.tsx', '.vue', '.json') or not f.is_file():
            continue
        if f.stat().st_size > 400_000:
            continue
        count += 1
        for path in ROUTE_PATH_RE.findall(f.read_text(encoding='utf-8', errors='replace')):
            if re.search(r'[:*{}$]', path):
                unresolved.append({'path': path, 'source': str(f.relative_to(root))})
                continue
            for base in cfg.get('entry_urls', [])[:1]:
                u = urljoin(base, path)
                if _path_permitted(u, cfg):
                    urls.append(u)
        if count >= 3000:
            break
    return {'candidate_urls': sorted(set(urls)), 'unresolved_routes': unresolved, 'scanned_files': count}


def _replay(page, seed_url, actions, cfg):
    timeout = int(cfg.get('navigation_timeout_ms', 16000))
    page.goto(seed_url, wait_until='domcontentloaded', timeout=timeout)
    page.wait_for_timeout(int(cfg.get('settle_ms', 450)))
    for a in actions:
        page.locator(a['selector']).first.click(timeout=4500, no_wait_after=True)
        page.wait_for_timeout(int(cfg.get('settle_ms', 450)))
    return page.evaluate(JS_SNAPSHOT)


def _safe_action(a):
    text = a.get('text', '')
    if a.get('disabled') or not text or DANGEROUS_RE.search(text):
        return False
    if a.get('type') == 'submit':
        return False
    if a.get('tag') == 'a' and a.get('href'):
        return False   # collected separately as navigable URL
    return bool(SAFE_ACTION_RE.search(text))


def explore_frontend(cfg, out_dir):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as e:
        raise RuntimeError('Install dependencies: pip install -r requirements.txt && python -m playwright install chromium') from e
    out_dir = Path(out_dir)
    pics = out_dir / 'screenshots' / 'frontend'
    pics.mkdir(parents=True, exist_ok=True)
    repo = discover_repo_routes(cfg)
    initial = list(dict.fromkeys((cfg.get('entry_urls') or []) + repo['candidate_urls']))
    if not initial:
        raise ValueError('No frontend.entry_urls in config; crawler needs at least one known entry URL')
    allowed = cfg.get('allowed_origins') or [f'{urlsplit(initial[0]).scheme}://{urlsplit(initial[0]).netloc}']
    cfg = {**cfg, 'allowed_origins': allowed}
    for u in initial:
        if not _path_permitted(u, cfg):
            raise ValueError(f'Initial URL not in permitted scope: {u}')
    queue = deque((url, [], None) for url in initial)
    scheduled = {(url, '[]') for url in initial}
    signatures = set()
    records, errors = [], []
    max_states = int(cfg.get('max_states', 100))
    max_depth = int(cfg.get('max_depth', 3))
    max_actions = int(cfg.get('max_actions_per_state', 12))
    with sync_playwright() as p:
        browser_args = {'headless': bool(cfg.get('headless', True))}
        if cfg.get('chromium_executable_path'):
            browser_args['executable_path'] = cfg['chromium_executable_path']
        browser = p.chromium.launch(**browser_args)
        ctx_opts = {'viewport': cfg.get('viewport', {'width': 375, 'height': 812}), 'ignore_https_errors': bool(cfg.get('ignore_https_errors', False)), 'service_workers': 'block'}
        storage_state = cfg.get('storage_state')
        if storage_state:
            if not Path(storage_state).exists():
                raise FileNotFoundError(f'storage_state file not found: {storage_state}')
            ctx_opts['storage_state'] = storage_state
        context = browser.new_context(**ctx_opts)
        # Optional unattended test login via environment-provided credentials.
        login = cfg.get('login') or {}
        if login.get('url'):
            login_page = context.new_page()
            try:
                username = os.getenv(login.get('username_env', 'TEST_USERNAME'))
                password = os.getenv(login.get('password_env', 'TEST_PASSWORD'))
                if not username or not password:
                    raise RuntimeError('Automated login configured but TEST_USERNAME / TEST_PASSWORD environment variables are absent')
                login_page.goto(login['url'], wait_until='domcontentloaded', timeout=int(cfg.get('navigation_timeout_ms', 16000)))
                login_page.locator(login.get('username_selector', 'input[name=username]')).fill(username)
                login_page.locator(login.get('password_selector', 'input[type=password]')).fill(password)
                login_page.locator(login.get('submit_selector', 'button[type=submit]')).click()
                login_page.wait_for_timeout(int(cfg.get('settle_ms', 450)) * 3)
            finally:
                login_page.close()
        # Keep exploration strictly non-destructive: only GET documents/resources; drop mutation requests.
        # Some SPAs rely on POST for read-only GraphQL; allow via config only in trusted test env.
        if cfg.get('block_mutations', True):
            def route_filter(route):
                if route.request.method.upper() in {'POST', 'PUT', 'PATCH', 'DELETE'}:
                    route.abort()
                else:
                    route.continue_()
            context.route('**/*', route_filter)
        while queue and len(records) < max_states:
            seed, actions, parent = queue.popleft()
            page = context.new_page()
            try:
                snap = _replay(page, seed, actions, cfg)
                url = page.url
                if not _path_permitted(url, cfg):
                    errors.append({'url': seed, 'actions': actions, 'error': f'Redirected outside allowed scope to {url}'})
                    continue
                signature = fingerprint(url + '|' + snap['text'] + '|' + '|'.join(snap['heading']))
                if signature in signatures:
                    continue
                signatures.add(signature)
                state_id = fingerprint(url + '|' + snap['text'] + '|' + str(actions))
                screenshot = pics / f'{state_id}.png'
                try:
                    page.screenshot(path=str(screenshot), full_page=bool(cfg.get('full_page_screenshot', False)), animations='disabled', timeout=15000)
                    screenshot_path = str(screenshot.resolve())
                except Exception as e:
                    screenshot_path = None
                    errors.append({'url': url, 'error': 'Screenshot: ' + str(e)})
                rec = {
                    'state_id': state_id, 'url': url, 'entry_url': seed, 'title': snap['title'],
                    'headings': snap['heading'], 'visible_text': snap['text'],
                    'state_description': '默认状态' if not actions else ' → '.join(a['text'] for a in actions),
                    'actions': actions, 'parent_state': parent, 'screenshot_path': screenshot_path,
                    'interactive_count': len(snap['interactive']), 'status': 'captured'
                }
                records.append(rec)
                if len(actions) < max_depth:
                    added = 0
                    for a in snap['interactive']:
                        if added >= max_actions:
                            break
                        href = a.get('href')
                        if a.get('tag') == 'a' and href:
                            target = urljoin(url, href)
                            if _path_permitted(target, cfg):
                                item = (target, '[]')
                                if item not in scheduled:
                                    queue.append((target, [], state_id))
                                    scheduled.add(item)
                                    added += 1
                        elif _safe_action(a):
                            new_actions = actions + [{'selector': a['selector'], 'text': a['text']}]
                            marker = (seed, str(new_actions))
                            if marker not in scheduled:
                                queue.append((seed, new_actions, state_id))
                                scheduled.add(marker)
                                added += 1
            except Exception as exc:
                errors.append({'url': seed, 'actions': actions, 'error': str(exc)[:450]})
            finally:
                page.close()
        context.close()
        browser.close()
    return {'states': records, 'errors': errors, 'count': len(records), 'repo_scan': repo,
            'queue_remaining': len(queue), 'limits': {'max_states': max_states, 'max_depth': max_depth}}
