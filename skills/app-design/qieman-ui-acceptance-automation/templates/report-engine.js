const META=REPORT.meta||{};
const DIMS=REPORT.dims||['尺寸布局','字体排版','颜色Token','组件状态','交互流程','暗黑模式','多端适配','可访问性'];
const ST=['待确认','待修复','修复中','待回归','已关闭'];
const ST_COLOR={'待确认':'#e0902a','待修复':'#ce4444','修复中':'#2878e3','待回归':'#7253ca','已关闭':'#16845f'};
const ST_SOFT={'待确认':'#fff6e8','待修复':'#fdebec','修复中':'#edf5ff','待回归':'#f3eeff','已关闭':'#e8f7f0'};
const CATS=['全部','UI 视觉','交互逻辑','暗黑模式','多端适配','内容规范','无障碍'];
const PRI_W={P0:30,P1:15,P2:5,P3:1};
const PRI_COLOR={P0:'#8f1d2c',P1:'#ce4444',P2:'#e0902a',P3:'#7a8fa8'};
const PRI_SHORT={P0:'阻断',P1:'高',P2:'中',P3:'低'};
const TGT_SEL=Object.assign({nav:'.nav-item',tab:'.tab',title:'h1',desc:'p',cta:'.btn--primary',cta2:'.btn:disabled',art:'.hero',card:'.card',tag:'.tag',metrics:'.metric',legend:'.legend',table:'table',cards:'.cards',input:'input',modal:'.dialog',close:'.dialog__close'},REPORT.selectors||{});
const PAGES=(REPORT.pages||[]).map(p=>({
  id:p.id,name:p.name,page:p.page||p.name,route:p.route||'—',platform:p.platform||(p.h5?'H5':'PC Web'),
  theme:p.theme||'light',scenario:p.scenario||'',desc:p.desc||'',node:p.node||'—',match:p.match||0,
  h5:!!(p.h5||(p.platform||'').toUpperCase().startsWith('H5')),nw:+p.nw||(p.h5?375:1440),nh:+p.nh||(p.h5?812:900),
  designShot:p.designShot||'',actualShot:p.actualShot||'',steps:p.steps||[]
}));
const ISSUES=(REPORT.issues||[]).map((i,idx)=>({
  id:i.id||('UI-'+String(idx+1).padStart(3,'0')+'-01'),pi:+i.pi||0,priority:i.priority||'P3',type:i.type||'UI 视觉',
  title:i.title||'未命名问题',loc:i.loc||'—',actual:i.actual||'—',expected:i.expected||'—',fix:i.fix||'按设计参数修正',
  conf:+i.conf||90,status0:i.status0||i.status||'待修复',status:i.status||i.status0||'待修复',dim:+i.dim||0,
  tgt:i.tgt||'card',fx:i.fx||'none',meas:i.meas&&i.meas.length>=3?i.meas:['设计值 → 实际值',i.expected||'—',i.actual||'—'],
  file:i.file||'—',del:i.del||i.actual||'—',add:i.add||i.expected||'—',step:+i.step||0,time:i.time||'',
  shared:!!i.shared,marks:i.marks||{},pin:+i.pin||0
}));
ISSUES.forEach(i=>{if(!i.pin){const arr=ISSUES.filter(x=>x.pi===i.pi);i.pin=arr.indexOf(i)+1}});
const PAGE_STEPS={};PAGES.forEach((p,i)=>{if(p.steps&&p.steps.length)PAGE_STEPS[String(i)]=p.steps});
function stepText(i){const arr=PAGE_STEPS[String(i.pi)]||['打开目标页面','等待页面渲染','核对关键参数','采集截图'];return '步骤 '+(i.step+1)+' · '+(arr[i.step]||arr[0])}

const LS='uiqa-report-'+(META.run_id||META.task_id||'v1.1');
const F={q:'',pri:'all',dim:'all',status:'all',plat:'all',page:'all',sort:'pri',pageSeg:'all'};
let LOG=[],SIGN=null,SEL=null;const D={mode:'side',val:50,after:false,listQ:'',listPri:'all',listSt:'all',listCat:'全部',view:'list'};
const BASE_LOG=META.logs||[];
function load(){try{const s=JSON.parse(localStorage.getItem(LS)||'null');if(!s)return;ISSUES.forEach(i=>{if(s.st&&s.st[i.id])i.status=s.st[i.id]});LOG=s.log||[];SIGN=s.sign||null}catch(e){}}
function save(){try{const st={};ISSUES.forEach(i=>st[i.id]=i.status);localStorage.setItem(LS,JSON.stringify({st,log:LOG.slice(0,60),sign:SIGN}))}catch(e){}}
function now(){const d=new Date();return [d.getHours(),d.getMinutes(),d.getSeconds()].map(n=>String(n).padStart(2,'0')).join(':')}
function addLog(t){LOG.unshift([now(),t]);save()}
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const $=id=>document.getElementById(id);
function toast(t){const x=$('toast');x.textContent=t;x.classList.add('show');clearTimeout(window._tt);window._tt=setTimeout(()=>x.classList.remove('show'),2600)}
function fillMeta(){
  const set=(id,v)=>{const el=$(id);if(el)el.textContent=v||'—'};
  document.title=(META.title||'AI UI 走查验收报告')+(META.run_id?'｜'+META.run_id:'');
  set('metaRun',META.run_id);set('metaCrumb',META.run_id);set('metaTopTitle',META.title);set('metaHeroTitle',META.title);
  const safeHref=u=>{const s=String(u||'').trim();if(!/^https?:\/\/[^\s<>"'`]+$/i.test(s))return '';try{const x=new URL(s);if(x.username||x.password)return '';if(x.protocol!=='http:'&&x.protocol!=='https:')return '';return x.href}catch(e){return ''}};
  const metaVal=v=>{const href=safeHref(v);return href?`<a href="${esc(href)}" target="_blank" rel="noopener noreferrer">${esc(href)}</a>`:esc(v||'—')};
  const cells=[['项目名称',META.project_name||META.project],['设计稿链接',META.design_url],['研发测试链接',META.test_url],['验收平台',META.platform],['验收人员',META.reviewer],['验收日期',META.date]];
  if($('metaGrid'))$('metaGrid').innerHTML='<thead><tr><th>项目</th><th>填写内容</th></tr></thead><tbody>'+cells.map(([k,v])=>`<tr><th>${esc(k)}</th><td>${metaVal(v)}</td></tr>`).join('')+'</tbody>';
  if($('navPageCnt'))$('navPageCnt').textContent=String(PAGES.length);
  if($('gateRuleHint'))$('gateRuleHint').textContent='4 项规则 · 覆盖、等级、数量、还原度全部通过才可放行';
  const steps=META.method_steps||[];
  if($('methodPipe'))$('methodPipe').innerHTML=steps.map(s=>`<div class="pstep"><div class="pc">${s.icon||'●'}</div><b>${esc(s.title||'')}</b><small>${esc(s.desc||'')}</small><em>${esc(s.stat||'')}</em></div>`).join('');
}

const isOpen=i=>i.status!=='已关闭';
const isScored=i=>isOpen(i)&&i.status!=='待确认';
function pageScore(pi,initial){return Math.max(0,100-ISSUES.filter(i=>i.pi===pi&&i.status!=='待确认'&&(initial||isOpen(i))).reduce((s,i)=>s+(PRI_W[i.priority]||1),0))}
function batchScore(list){const n=p=>list.filter(i=>i.priority===p).length;return Math.max(0,100-30*n('P0')-15*n('P1')-5*n('P2')-1*n('P3'))}
function stats(){
  const open=ISSUES.filter(isOpen),scored=ISSUES.filter(isScored),pending=open.filter(i=>i.status==='待确认');
  const by=p=>scored.filter(i=>i.priority===p).length;
  const cells=new Set(scored.map(i=>i.pi+'|'+i.dim)).size,total=Math.max(1,PAGES.length*DIMS.length);
  const score=batchScore(scored),score0=batchScore(ISSUES.filter(i=>i.status0!=='待确认'));
  const covered=PAGES.filter(p=>p.actualShot).length;
  const coverOk=PAGES.length>0&&PAGES.every(p=>p.actualShot);
  const gradeOk=by('P0')===0&&by('P1')===0&&by('P2')===0;
  const countOk=scored.length<=4&&scored.every(i=>i.priority==='P3');
  const scoreOk=score>=92;
  const gates=[
    {name:'测试覆盖',rule:'必测画面都要有实现截图，未覆盖不能记为通过',val:covered,txt:covered+' / '+PAGES.length,unit:'先看覆盖',pass:coverOk,ratio:PAGES.length?covered/PAGES.length:0,block:true},
    {name:'缺陷等级',rule:'有效未修复问题中 P0、P1、P2 全部为 0',val:by('P0')+by('P1')+by('P2'),txt:'P0 '+by('P0')+' / P1 '+by('P1')+' / P2 '+by('P2'),unit:'阈值全部为 0',pass:gradeOk,ratio:gradeOk?1:0,block:true},
    {name:'问题数量',rule:'去重后的有效未修复问题为 0–4 个，且全部是 P3',val:scored.length,txt:scored.length+' 个',unit:'阈值 0–4，且全是 P3',pass:countOk,ratio:scored.length<=4?1:0,block:true},
    {name:'还原度评分',rule:'100 − 30×P0 − 15×P1 − 5×P2 − 1×P3，须 ≥ 92。待确认不扣分',val:score,txt:score+' 分',unit:'阈值 ≥ 92',pass:scoreOk,ratio:Math.min(1,score/92),block:true}
  ];
  const passN=gates.filter(g=>g.pass).length;
  const why=!coverOk?'必测画面未覆盖。':(!gradeOk?'存在 P0–P2。':(!countOk?'有效问题不少于 5 个，或遗留问题不全是 P3。':'还原度低于 92。'));
  const verdict=(coverOk&&gradeOk&&countOk&&scoreOk)?{k:'ok',t:'通过',c:'#4fe0a8',why:''}:{k:'block',t:'不通过',c:'#ff7a7a',why};
  return {open,scored,pending,by,cells,total,score,score0,gates,passN,verdict,closed:ISSUES.length-open.length,cp:1-cells/total,lowConf:pending.length};
}
function screenHTML(p,fx,modal,role){
  const src=role==='design'?p.designShot:p.actualShot;
  if(src){
    const pi=PAGES.indexOf(p);
    const boxes=role==='actual'?ISSUES.filter(i=>i.pi===pi&&i.marks&&i.marks.actual).map(i=>{
      const m=i.marks.actual;
      return `<i class="hot" data-mark="${esc(i.id)}" style="left:${m[0]}%;top:${m[1]}%;width:${m[2]}%;height:${m[3]}%"></i>`;
    }).join(''):'';
    return `<div class="scr shot ${p.h5?'h5':'pc'}"><img alt="${esc(role==='design'?'设计稿':'现有界面')}" src="${esc(src)}"><div class="hots">${boxes}</div></div>`;
  }
  return `<div class="scr h5 empty-shot" style="display:grid;place-items:center;padding:28px;text-align:center;color:#7a8798;background:#f6f8fb">没有${role==='design'?'设计截图':'现有界面截图'}。这个画面未覆盖，不能记为通过。</div>`;
}
function fxFor(pi,excludeId){return [...new Set(ISSUES.filter(i=>i.pi===pi&&isOpen(i)&&i.id!==excludeId&&i.fx!=='none').map(i=>i.fx))]}
function emptyPane(role){
  return `<div class="empty-pane">没有${role==='design'?'设计截图':'现有界面截图'}。这个画面未覆盖，不能记为通过。</div>`;
}
function vpHTML(p,o){
  if(o.design&&!o.actual&&!p.designShot)return emptyPane('design');
  if(o.actual&&!o.design&&!p.actualShot)return emptyPane('actual');
  return `<div class="vpbox ${p.h5?'h5':''} ${o.cls||''}" data-nw="${p.nw}" data-nh="${p.nh}" data-pi="${PAGES.indexOf(p)}" style="--nw:${p.nw}px;--nh:${p.nh}px">
   ${o.design?`<div class="layer ld">${screenHTML(p,[],o.modal,'design')}</div>`:''}
   ${o.actual?`<div class="layer la">${screenHTML(p,o.clean?[]:fxFor(PAGES.indexOf(p),o.exclude),o.modal,'actual')}</div>`:''}
   <div class="layer lp"></div>${o.extra||''}</div>`;
}
function relRect(el,root,k){const a=el.getBoundingClientRect(),b=root.getBoundingClientRect();return {x:(a.left-b.left)/k,y:(a.top-b.top)/k,w:a.width/k,h:a.height/k}}
function layoutPins(box,o){
  const lp=box.querySelector('.lp');if(!lp||!o.pins)return;
  const scr=box.querySelector('.la .scr');if(!scr)return;
  const pi=+box.dataset.pi,list=ISSUES.filter(i=>i.pi===pi);let html='';const kk=parseFloat(box.style.getPropertyValue('--k'))||(box.clientWidth/+box.dataset.nw)||1;
  list.forEach(i=>{
    if(o.onlyOpen&&!isOpen(i))return;
    const shot=scr.classList.contains('shot');
    const el=shot?scr.querySelector('[data-mark="'+i.id+'"]'):(scr.querySelector('[data-t="'+i.tgt+'"]')||scr.querySelector('[data-t="card"]'));
    if(!el)return;
    const r=relRect(el,scr,kk),sel=SEL===i.id&&o.markSel,closed=!isOpen(i);
    const pad=6;
    html+=`<div class="diffbox ${i.priority} ${sel?'sel':''} ${closed?'closed':''}" data-label="${esc('#'+issueNo(i)+' '+i.title)}" style="left:${r.x-pad}px;top:${r.y-pad}px;width:${r.w+pad*2}px;height:${r.h+pad*2}px"></div>`;
    const px=Math.min(r.x+r.w-10,p0(scr).w-14),py=Math.max(r.y+Math.min(18,r.h/2),14);
    const pinTag=o.click?'button':'span';
    html+=`<${pinTag} class="pin ${i.priority} ${sel?'sel':''} ${closed?'closed':''}" data-id="${i.id}" style="left:${px}px;top:${py}px" title="${esc(i.id+' · '+i.title)}" ${o.click?`onclick="event.stopPropagation();openIssue('${i.id}')"`:''}>${closed?'✓':issueNo(i)}</${pinTag}>`;
  });
  lp.innerHTML=html;
}
const p0=scr=>({w:scr.offsetWidth,h:scr.offsetHeight});
function fit(box){
  const nw=+box.dataset.nw,nh=+box.dataset.nh,w=box.clientWidth;
  if(!w||!nw)return;
  const k=w/nw;
  box.style.setProperty('--k',k);
  box.style.height=(nh*k)+'px';
}
const RO=new ResizeObserver(es=>es.forEach(e=>fit(e.target)));
function observeAll(root){(root||document).querySelectorAll('.vpbox').forEach(b=>{fit(b);RO.observe(b)})}
function bindShots(root){
  (root||document).querySelectorAll('.vpbox').forEach(box=>{
    const img=box.querySelector('.layer img');
    if(!img)return;
    const apply=()=>{
      if(!img.naturalWidth)return;
      const nw=+box.dataset.nw||375;
      const nh=Math.max(1,Math.round(nw*img.naturalHeight/img.naturalWidth));
      box.dataset.nh=String(nh);
      box.style.setProperty('--nw',nw+'px');
      box.style.setProperty('--nh',nh+'px');
      fit(box);
      if(box.__o)layoutPins(box,box.__o);
    };
    if(img.complete&&img.naturalWidth)apply();
    else img.addEventListener('load',apply,{once:true});
  });
}
function renderHero(S){
  const v=S.verdict,r=70,C=2*Math.PI*r;
  $('verdictBox').innerHTML=`<span class="verdict ${v.k}"><i></i>发布门禁：${v.t}</span>`;
  if($('ringWrap'))$('ringWrap').innerHTML=`<svg width="176" height="176" viewBox="0 0 176 176"><circle cx="88" cy="88" r="${r}" fill="none" stroke="#ffffff1c" stroke-width="12"/><circle id="ringArc" cx="88" cy="88" r="${r}" fill="none" stroke="${v.c}" stroke-width="12" stroke-linecap="round" stroke-dasharray="${C}" stroke-dashoffset="${C*(1-S.score/100)}"></circle></svg><div class="ring-c"><b>${S.score}</b><small>还原度 / 100</small></div>`;
  const closedRate=ISSUES.length?Math.round(S.closed/ISSUES.length*100):0;
  const k=[['走查页面',PAGES.length,'页','PC '+PAGES.filter(p=>!p.h5).length+' · H5 '+PAGES.filter(p=>p.h5).length,''],['发现问题',ISSUES.length,'个','点击查看详情','issues'],['未关闭',S.open.length,'个',S.open.length?'点击查看详情':'全部已关闭','open'],['修复闭环率',closedRate,'%',S.closed+' / '+ISSUES.length+' 已关闭','fix'],['检查点通过率',(S.cp*100).toFixed(1),'%',(S.total-S.cells)+' / '+S.total+' 通过','']];
  $('kpis').innerHTML=k.map(x=>`<div class="kpi ${x[4]?'clk':''}" ${x[4]?`onclick="kpiGo('${x[4]}')"`:''}><small>${x[0]}</small><b>${x[1]}<em>${x[2]}</em></b><div class="hint">${x[3]}</div></div>`).join('');
  const st=$('stamp');
  if(SIGN){st.className='stamp show '+(SIGN.v==='cond'?'warn':SIGN.v==='rej'?'rej':'');st.innerHTML=({pass:'已签收 · 通过',cond:'有条件通过',rej:'已驳回'})[SIGN.v]+`<small>${esc(SIGN.who)} · ${esc(SIGN.t)}</small>`}else st.className='stamp';
  $('navGate').textContent=S.passN+'/'+S.gates.length;
}
function kpiGo(k){
  if(k==='issues'){if(!ISSUES.length){toast('没有问题');return}openList(ISSUES.slice());return}
  if(k==='open'){const o=ISSUES.filter(isOpen);if(!o.length){toast('全部问题已关闭');return}openList(o);return}
  go(k);
}
function go(id){document.getElementById(id).scrollIntoView({behavior:'smooth'})}
function renderGates(S){
  $('gateSum').className='pill '+(S.passN===S.gates.length?'green':S.verdict.k==='block'?'red':'orange');$('gateSum').textContent=S.passN+' / '+S.gates.length+' 通过';
  $('gateList').innerHTML=S.gates.map(g=>{const cls=g.pass?'pass':(g.block?'fail':'warn');return `<div class="gate ${cls}"><div class="gi">${g.pass?'✓':g.block?'✕':'!'}</div><div><b>${g.name}${g.block?' <span class="pill red" style="margin-left:4px">阻断项</span>':''}</b><small>${g.rule}</small></div><div class="meter"><i style="width:${Math.max(4,Math.round(g.ratio*100))}%"></i></div><div class="gv">${g.txt}<small>${g.unit}</small></div></div>`}).join('');
  const steps=[];
  const p1=S.open.filter(i=>i.priority==='P1');
  if(p1.length)steps.push([`优先处理 <b>${p1.length} 个 P1</b> 问题（如「${esc(p1[0].title)}」等）`,'P1 发布前必须修复。',['查看 P1',`filterBy('pri','P1')`]]);
  if(S.pending.length)steps.push([`还有 <b>${S.pending.length} 个待确认</b>，不计入扣分`,'状态对不上或没有实现截图的项，不能写成确证问题，也不能记为通过。',['查看待确认',`filterBy('status','待确认')`]]);
  const sh=S.open.filter(i=>i.shared).length;if(sh)steps.push([`先修复 <b>${sh} 个公共组件</b>问题`,'一次修复可覆盖多个页面。',['查看收益',"go('fix')"]]);
  const rg=ISSUES.filter(i=>i.status==='待回归').length;if(rg)steps.push([`对 <b>${rg} 个待回归</b>问题执行回归验证`,'回归通过后自动关闭并重算门禁。',['查看待回归',`filterBy('status','待回归')`]]);
  if(!steps.length){
    if(S.verdict.k==='ok')steps.push(['所有门禁已通过，<b>可进入签收</b>','建议保留本次基准截图作为下一轮回归对照。',['去签收',"go('signoff')"]]);
    else steps.push([`还有 <b>${S.gates.length-S.passN} 项门禁</b>未达标`,'未覆盖的画面不能记为通过。',['查看门禁',"go('gates')"]]);
  }
  $('nextSteps').innerHTML=steps.map((s,i)=>`<div class="next-step"><div class="n">${i+1}</div><div><p>${s[0]}</p><small>${s[1]}</small><button class="btn sm" onclick="${s[2][1]}">${s[2][0]} →</button></div></div>`).join('');
}
function renderDist(S){
  const pris=['P0','P1','P2','P3'].map(p=>({p,t:ISSUES.filter(i=>i.priority===p).length,o:S.by(p)})).filter(x=>x.t||x.p!=='P0');
  const R=52,C=2*Math.PI*R;let off=0;const tot=ISSUES.length;
  const arcs=tot?pris.map(x=>{const len=x.t/tot*C;const a=`<circle cx="70" cy="70" r="${R}" fill="none" stroke="${PRI_COLOR[x.p]}" stroke-width="16" stroke-dasharray="${Math.max(0,len-2)} ${C-len+2}" stroke-dashoffset="${-off}" onclick="filterBy('pri','${x.p}')"><title>${x.p}：${x.t} 个</title></circle>`;off+=len;return a}).join(''):'';
  $('donut').innerHTML=`<svg width="140" height="140" viewBox="0 0 140 140"><g transform="rotate(-90 70 70)">${arcs}</g><text x="70" y="68" text-anchor="middle" font-size="26" font-weight="700" font-family="DIN Alternate,Avenir Next,sans-serif" fill="#202d3d">${tot}</text><text x="70" y="86" text-anchor="middle" font-size="10" fill="#7a8798">累计发现</text></svg>
  <div class="legend-rows">${pris.map(x=>`<div class="lg-row ${F.pri===x.p?'on':''}" onclick="filterBy('pri','${x.p}')"><i style="background:${PRI_COLOR[x.p]}"></i><span><b>${x.p}</b> ${PRI_SHORT[x.p]}</span><span class="num"><b>${x.t}</b></span><small>未关闭 ${x.o}</small></div>`).join('')}</div>`;
  const dimStat=DIMS.map((d,i)=>({d,i,t:ISSUES.filter(x=>x.dim===i).length,o:S.open.filter(x=>x.dim===i).length}));const mx=Math.max(1,...dimStat.map(x=>x.t));
  $('dimBars').innerHTML=dimStat.map(x=>`<div class="db ${F.dim==x.i&&F.dim!=='all'?'on':''}" onclick="filterBy('dim',${x.i})"><b>${x.d}</b><div class="track"><i class="t1" style="width:${x.t/mx*100}%"></i><i class="t2" style="width:${x.o/mx*100}%"></i></div><div class="v">${x.o}<small> / ${x.t}</small></div></div>`).join('');
  const cnt=ST.map(s=>ISSUES.filter(i=>i.status===s).length);
  $('funnel').innerHTML=ST.map((s,i)=>cnt[i]?`<button style="flex:${cnt[i]};background:${ST_COLOR[s]}" title="${s} ${cnt[i]}" onclick="filterBy('status','${s}')">${cnt[i]}</button>`:'').join('');
  $('stRows').innerHTML=ST.map((s,i)=>`<div class="st-row" onclick="filterBy('status','${s}')"><i style="background:${ST_COLOR[s]}"></i><b style="font-weight:600">${s}</b><span class="c">${cnt[i]}</span></div>`).join('');
  const shared=S.open.filter(i=>i.shared);const pgs=new Set(ISSUES.filter(i=>i.shared).map(i=>i.pi)).size;
  $('insight').innerHTML=`<span>✦</span><span>${ISSUES.filter(i=>i.shared).length?`<b>${ISSUES.filter(i=>i.shared).length} 个问题</b>定位在公共组件，涉及 ${pgs} 个页面；${shared.length?'优先修复可显著降低重复问题。':'公共组件问题已全部处理。'}`:'本次没有定位到公共组件问题。待确认不扣分，设计稿截图不得标注。'}</span>`;
  const pc=ISSUES.filter(i=>PAGES[i.pi]&&!PAGES[i.pi].h5),h5=ISSUES.filter(i=>PAGES[i.pi]&&PAGES[i.pi].h5);
  $('plat').innerHTML=`<div><small>PC Web · ${PAGES.filter(p=>!p.h5).length} 页</small><b>${pc.length}</b> <span>个问题 · 未关闭 ${pc.filter(isOpen).length}</span></div><div><small>H5 · ${PAGES.filter(p=>p.h5).length} 页</small><b>${h5.length}</b> <span>个问题 · 未关闭 ${h5.filter(isOpen).length}</span></div>`;
}
function pageCard(i,opt){
  opt=opt||{};
  const p=PAGES[i],is=ISSUES.filter(x=>x.pi===i);
  const open=opt.passed?[]:is.filter(isOpen);
  const done=!open.length&&!!p.actualShot;
  const st=!p.actualShot?{k:'gap',t:'未覆盖'}:(done?{k:'fixed',t:'已修复'}:{k:'todo',t:'待修复'});
  const order=['P0','P1','P2','P3'];
  const pris=[...new Set(is.map(x=>x.priority))].sort((a,b)=>order.indexOf(a)-order.indexOf(b));
  const chips=pris.map(pr=>`<span class="pg-pri ${pr}" title="${esc(pr)}">${pr}</span>`).join('');
  const src=p.actualShot||'';
  const thumb=src?`<img alt="${esc(p.name)}" src="${esc(src)}">`:`<div class="pg-empty">暂无截图</div>`;
  const body=`<div class="pg-thumb">${thumb}</div><div class="pg-info"><div class="l1"><b>${esc(p.name)}</b><span class="pg-st ${st.k}">${st.t}</span></div><div class="pg-pris${done?' is-fixed':''}">${chips}</div><div class="pg-count">${is.length}个UI问题</div></div>`;
  if(opt.preview)return `<div class="pg is-${st.k} is-preview">${body}</div>`;
  return `<button class="pg is-${st.k}" onclick="openPage(${i})">${body}</button>`;
}
function renderPages(){
  const g=$('pageGrid');const seg=F.pageSeg;
  const openPages=PAGES.filter((_,i)=>ISSUES.some(x=>x.pi===i&&isOpen(x))).length;
  const passPages=PAGES.filter((p,i)=>p.actualShot&&!ISSUES.some(x=>x.pi===i&&isOpen(x))).length;
  const setTxt=(v,t)=>{const b=$('pgFilter').querySelector('[data-v="'+v+'"]');if(b)b.textContent=t};
  setTxt('all','全部 '+PAGES.length);setTxt('open','有未关闭 '+openPages);setTxt('clean','已通过 '+passPages);
  const list=PAGES.map((p,i)=>({p,i})).filter(({p,i})=>{const open=ISSUES.filter(x=>x.pi===i&&isOpen(x)).length;return seg==='all'||(seg==='open'&&open)||(seg==='clean'&&!open&&p.actualShot)||p.platform===seg});
  if(!list.length){
    g.innerHTML=seg==='clean'
      ?`<div class="pass-empty">${PAGES[0]?pageCard(0,{passed:true,preview:true}):''}<div class="pass-note"><div class="k">状态示意</div><b>已修复</b><p>当前没有页面达到已修复。某一页的问题全部关闭且有实现截图后，会出现在这里。</p></div></div>`
      :'<div class="empty" style="grid-column:1/-1">没有符合条件的页面</div>';
    return;
  }
  g.innerHTML=list.map(({i})=>pageCard(i)).join('');
}
function filtered(){
  const q=F.q.trim().toLowerCase();
  let a=ISSUES.filter(i=>{const p=PAGES[i.pi]||{};
    if(F.pri!=='all'&&i.priority!==F.pri)return false;
    if(F.dim!=='all'&&String(i.dim)!==String(F.dim))return false;
    if(F.status==='open'){if(!isOpen(i))return false}else if(F.status!=='all'&&i.status!==F.status)return false;
    if(F.plat!=='all'&&p.platform!==F.plat)return false;
    if(F.page!=='all'&&i.pi!==F.page)return false;
    if(q&&!(i.title+i.id+(p.name||'')+i.file+i.loc+i.type).toLowerCase().includes(q))return false;return true});
  const pr={P0:0,P1:1,P2:2,P3:3};
  a.sort((x,y)=>F.sort==='conf'?x.conf-y.conf:F.sort==='page'?(x.pi-y.pi||pr[x.priority]-pr[y.priority]):(pr[x.priority]-pr[y.priority]||x.id.localeCompare(y.id)));
  return a;
}
let SORTED=[];
function pageIssues(pi){const pr={P0:0,P1:1,P2:2,P3:3};return ISSUES.filter(i=>i.pi===pi).sort((a,b)=>pr[a.priority]-pr[b.priority]||a.pin-b.pin)}
function globalIssues(){const pr={P0:0,P1:1,P2:2,P3:3};return ISSUES.slice().sort((a,b)=>pr[a.priority]-pr[b.priority]||a.pi-b.pi||a.pin-b.pin)}
function issueCat(i){
  const d=DIMS[i.dim]||'',t=String(i.type||'');
  if(d==='暗黑模式'||/暗黑/.test(t))return '暗黑模式';
  if(d==='多端适配'||/适配|响应/.test(t))return '多端适配';
  if(d==='可访问性'||/无障碍|可访问/.test(t))return '无障碍';
  if(d==='交互流程'||/交互/.test(t))return '交互逻辑';
  if(/内容|文案/.test(t+d))return '内容规范';
  return 'UI 视觉';
}
function issueImpact(i){return i.priority==='P0'?'主流程阻断':PRI_SHORT[i.priority]+'优先级'}
function currentPageIndex(){
  const i=issue();
  if(i&&PAGES[i.pi])return i.pi;
  return 0;
}
function listIssues(){
  const q=(D.listQ||'').trim().toLowerCase();
  return pageIssues(currentPageIndex()).filter(x=>{
    if(D.listPri!=='all'&&x.priority!==D.listPri)return false;
    if(D.listSt!=='all'&&x.status!==D.listSt)return false;
    if(D.listCat!=='全部'&&issueCat(x)!==D.listCat)return false;
    if(!q)return true;
    const p=PAGES[x.pi]||{};
    return [x.title,x.id,x.loc,x.priority,x.status,x.type,p.name,issueCat(x)].join(' ').toLowerCase().includes(q);
  });
}
function stPill(s){return `<span class="st-pill" style="background:${ST_SOFT[s]||'#edf1f6'};color:${ST_COLOR[s]||'#66758a'}">${esc(s)}</span>`}
function issueNo(i){
  if(!i)return 1;
  const list=pageIssues(i.pi);
  const k=list.findIndex(x=>x.id===i.id);
  return k>=0?k+1:i.pin||1;
}
function issueListRows(selected){
  const rows=listIssues();
  return rows.map(x=>`<button type="button" class="il-row ${selected&&x.id===selected.id?'on':''}" onclick="openIssue('${x.id}',pageIssues(${x.pi}))"><span class="il-no" style="background:${PRI_COLOR[x.priority]||'#ce4444'}">${issueNo(x)}</span><div><b>${esc(x.title)}</b><small>${esc(x.priority)}·${esc(issueCat(x))} · ${esc(issueImpact(x))}</small></div>${stPill(x.status)}</button>`).join('')||'<div class="sub" style="padding:14px 10px">没有匹配的问题</div>';
}
function issueListHTML(selected){
  const n=listIssues().length;
  const opts=(arr,cur,all)=>`<option value="all"${cur==='all'?' selected':''}>${all}</option>`+arr.map(v=>`<option value="${esc(v)}"${cur===v?' selected':''}>${esc(v)}</option>`).join('');
  return `<div class="ilist"><div class="ilist-h"><div><b>问题清单</b><small>仅当前页标注，按优先级排序</small></div><span class="ilist-cnt">${n} 条</span></div>
    <div class="ilist-tools"><div class="ilist-filters"><input class="ilist-q" placeholder="搜索问题、组件或源码..." value="${esc(D.listQ||'')}" oninput="D.listQ=this.value;refreshIssueList()"><select class="ilist-sel" onchange="D.listPri=this.value;refreshIssueList()" aria-label="优先级">${opts(['P0','P1','P2','P3'],D.listPri,'全部优先级')}</select><select class="ilist-sel" onchange="D.listSt=this.value;refreshIssueList()" aria-label="状态">${opts(ST,D.listSt,'全部状态')}</select></div>
    <div class="ilist-cats">${CATS.map(c=>`<button type="button" class="icat ${D.listCat===c?'on':''}" onclick="D.listCat='${c}';refreshIssueList()">${c}</button>`).join('')}</div></div>
    <div class="ilist-rows" id="ilistRows">${issueListRows(selected)}</div></div>`;
}
function refreshIssueList(){
  const box=$('ilistRows');if(box)box.innerHTML=issueListRows(issue());
  const cnt=document.querySelector('.ilist-cnt');if(cnt)cnt.textContent=listIssues().length+' 条';
  document.querySelectorAll('.icat').forEach(b=>b.classList.toggle('on',b.textContent===D.listCat));
}
function openList(list){
  SORTED=list&&list.length?list:globalIssues();
  const first=SORTED.find(isOpen)||SORTED[0];
  if(!first){toast('没有问题');return}
  D.view='list';SEL=first.id;
  renderDrawer();$('drawer').classList.add('show');$('ov').classList.add('show');document.body.style.overflow='hidden';
  renderPages();
}
function openPage(pi){
  const list=pageIssues(pi);
  if(!list.length){toast((PAGES[pi]||{}).name+' 没有发现问题');return}
  const first=list.find(isOpen)||list[0];
  SORTED=list;D.view='list';SEL=first.id;
  renderDrawer();$('drawer').classList.add('show');$('ov').classList.add('show');document.body.style.overflow='hidden';
  renderPages();
}
function showIssueList(){D.view='list';renderDrawer(true)}
function clearFilters(){Object.assign(F,{q:'',pri:'all',dim:'all',status:'all',plat:'all',page:'all'})}
function filterBy(k,v){
  const same=F[k]==v&&v!=='all';
  clearFilters();
  if(!same&&v!=='all')F[k]=v;
  const a=filtered();
  renderDist(stats());
  if(!a.length){toast('没有符合条件的问题');return}
  openList(a);
}
function renderFix(){
  $('kanban').innerHTML=ST.map(s=>{const a=ISSUES.filter(i=>i.status===s).sort((x,y)=>x.priority.localeCompare(y.priority));
    return `<div class="kcol"><div class="kh"><i style="background:${ST_COLOR[s]}"></i>${s}<span>${a.length}</span></div>${a.map(i=>`<button class="kc" onclick="openIssue('${i.id}')"><div class="r1"><span class="chip ${i.priority}">${i.priority}</span><small>${i.id}</small></div><b>${esc(i.title)}</b></button>`).join('')||'<div class="sub" style="text-align:center;padding:14px 0">—</div>'}</div>`}).join('');
  const c=(s,f)=>ISSUES.filter(i=>i.status===s&&(!f||f(i))).length;
  const low=i=>i.priority!=='P0'&&i.priority!=='P1';
  const defs=[[1,'① 确认问题',c('待确认')],[2,'② AI 修复 P2/P3',c('待修复',low)],[3,'③ 完成修复',c('修复中')],[4,'④ 回归并关闭',c('待回归')]];
  defs.forEach(d=>{const b=$('b'+d[0]);if(b){b.textContent=d[1]+'（'+d[2]+'）';b.disabled=!d[2]}});
  if($('bAll'))$('bAll').disabled=autoRunning||!ISSUES.some(i=>isOpen(i)&&i.priority!=='P0'&&i.priority!=='P1');
}
const NEXT={'待确认':'待修复','待修复':'修复中','修复中':'待回归','待回归':'已关闭'};
function setStatus(i,s,note){const old=i.status;i.status=s;addLog(`${i.id}「${i.title}」：${old} → ${s}${note?'（'+note+'）':''}`)}
function bulk(n){
  const map={1:['待确认',()=>true],2:['待修复',i=>i.priority!=='P0'&&i.priority!=='P1'],3:['修复中',()=>true],4:['待回归',()=>true]};
  const [from,f]=map[n];const t=ISSUES.filter(i=>i.status===from&&f(i));if(!t.length)return;
  t.forEach((i,k)=>setTimeout(()=>{setStatus(i,NEXT[from],n===2?'AI 自动提交补丁':n===4?'回归通过':'批量');renderAll()},k*110));
  toast(`已批量推进 ${t.length} 条问题 → ${NEXT[from]}`);
}
let autoRunning=false;
function runAuto(){
  if(autoRunning)return;
  const targets=ISSUES.filter(i=>isOpen(i)&&i.priority!=='P0'&&i.priority!=='P1');
  if(!targets.length){toast('没有可自动处理的 P2 / P3 问题');return}
  autoRunning=true;const btn=$('bAll');btn.disabled=true;btn.textContent='⟳ AI 正在修复并回归…';
  addLog('触发 P2 / P3 自动修复闭环');
  let delay=0;
  targets.forEach(i=>{let cur=i.status;while(cur!=='已关闭'){const nx=NEXT[cur];delay+=120;((it,n)=>setTimeout(()=>{setStatus(it,n,n==='已关闭'?'回归通过':'AI 自动');renderAll()},delay))(i,nx);cur=nx}});
  setTimeout(()=>{autoRunning=false;btn.textContent='✦ 一键执行 P2 / P3 自动修复闭环';renderAll();toast('P2 / P3 闭环完成；剩余 P0 / P1 需人工审核')},delay+350);
}
function openIssue(id,list){
  if(list)SORTED=list;
  else if(!SORTED.some(x=>x.id===id)){const hit=ISSUES.find(x=>x.id===id);if(hit)SORTED=pageIssues(hit.pi)}
  if(SEL!==id){D.after=false}
  D.view='detail';SEL=id;renderDrawer();$('drawer').classList.add('show');$('ov').classList.add('show');document.body.style.overflow='hidden';
  renderPages();
}
function closeDrawer(){$('drawer').classList.remove('show');$('ov').classList.remove('show');document.body.style.overflow='';SEL=null;renderPages()}
function stepIssue(d){const cur=issue();const list=cur?pageIssues(cur.pi):(SORTED.length?SORTED:filtered());const k=list.findIndex(i=>i.id===SEL);if(k<0)return;const n=list[(k+d+list.length)%list.length];D.after=false;SEL=n.id;renderDrawer()}
function issue(){return ISSUES.find(i=>i.id===SEL)}
function advance(){const i=issue();const nx=i.status==='已关闭'?'待确认':NEXT[i.status];setStatus(i,nx,i.status==='已关闭'?'重新打开':'人工操作');if(nx==='已关闭')toast(i.id+' 已关闭，门禁已重算');renderAll()}
function setIssueStatus(s){const i=issue();if(i.status===s)return;setStatus(i,s,'手动切换');renderAll()}
function setMode(m){D.mode=m;renderDrawer(true)}
function applyCmp(){
  const box=document.querySelector('#cmpHost .vpbox.main');if(!box)return;
  const la=box.querySelector('.la');
  if(!la)return;
  if(D.mode==='overlay'){la.style.clipPath='';la.style.opacity=D.val/100}
}
function issueDetailHTML(i,p){
  const stIdx=ST.indexOf(i.status);
  const risk=i.priority==='P0'||i.priority==='P1'?(i.shared?'中高：改动位于公共组件，需人工审核。':'中：影响核心体验，建议人工审核补丁后合并。'):(i.shared?'中：公共组件改动。':'低：仅影响本页面样式。');
  return `<div class="idetail"><button type="button" class="back-list" onclick="showIssueList()">‹ 问题清单</button>
    <div class="prob-head"><h3>${issueNo(i)}、${esc(i.title)}</h3><span class="st-badge" style="background:${ST_COLOR[i.status]}">${esc(i.status)}</span></div>
    <div class="dsec"><div class="kicker">预期与现状</div><div class="ea"><div class="e"><label>设计预期</label>${esc(i.expected)}</div><div class="a"><label>实际表现</label>${esc(i.actual)}</div></div></div>
    <div class="dsec"><div class="kicker">解决建议</div><div class="solve"><p>${esc(i.fix)}</p><div class="file">${esc(i.file)}</div><div class="risk">风险：${esc(risk)}</div></div></div>
    <div class="dsec"><div class="kicker">复现</div><div class="repro">打开 <code>${esc(p.route)}</code>（${p.platform} · ${p.theme==='dark'?'暗黑':'浅色'}）→ ${esc(stepText(i))} → 观察「${esc(i.loc)}」。证据：截图 · DOM 快照 · 视觉 Diff</div></div>
    <div class="stepper">${ST.map((s,k)=>`<button class="${k<stIdx?'past':''} ${k===stIdx?'cur '+(s==='已关闭'?'closed':''):''}" onclick="setIssueStatus('${s}')">${s}</button>`).join('')}</div></div>`;
}
function renderDrawer(keep){
  if(D.mode==='swipe')D.mode='side';
  const i=issue();if(!i)return;const p=PAGES[i.pi]||PAGES[0]||{name:'—',route:'—',platform:'H5',theme:'light',node:'—',h5:true,nw:375,nh:812};const dr=$('drawer');const sc=keep?dr.querySelector('.dr-right')?.scrollTop:0,sl=keep?dr.querySelector('.dr-left')?.scrollTop:0;
  const modal=['modal','close'].includes(i.tgt);const exclude=D.after?i.id:null;
  const list=pageIssues(i.pi);const idx=Math.max(0,list.findIndex(x=>x.id===i.id));
  let stage='';
  if(D.mode==='side'){
    stage=`<div class="cmp-side ${p.h5?'h5':''}"><div><div class="pane-t">设计稿</div>${vpHTML(p,{design:true,modal,cls:'main'})}</div>
    <div><div class="pane-t">实现稿</div>${vpHTML(p,{actual:true,modal,exclude,cls:'main'})}</div></div>`;
  }else{
    if(D.mode==='overlay'){
      const tag=`<span class="vtag" style="left:8px">设计稿（底）+ 实现稿（叠加）</span>`;
      stage=`<div class="cmp-one ${p.h5?'h5':''}">${vpHTML(p,{design:true,actual:true,modal,exclude,cls:'main',extra:tag})}</div>`;
    }else{
      stage=`<div class="cmp-one ${p.h5?'h5':''}"><div class="pane-t">实现稿</div>${vpHTML(p,{actual:true,modal,exclude,cls:'main actualmode'})}</div>`;
    }
  }
  const rng=D.mode==='overlay'?`<div class="cmp-range"><span>设计稿</span><input type="range" min="0" max="100" value="${D.val}" oninput="D.val=+this.value;applyCmp()" aria-label="对比滑块"><span>实现稿</span></div>`:'';
  const m=i.meas;
  const right=D.view==='list'?issueListHTML(i):issueDetailHTML(i,p);
  dr.innerHTML=`<div class="dr-head"><span class="chip ${i.priority}">${i.priority}</span><span class="id">${esc(i.id)}</span><span class="pg-n">${esc(p.name)}</span><span class="sub">${esc(p.route)} · ${p.platform}${p.theme==='dark'?' · 暗黑':''}</span><span class="sp"></span><span class="sub num">${idx+1} / ${list.length||1}</span><button class="ibtn" onclick="stepIssue(-1)" title="上一条 (←)">‹</button><button class="ibtn" onclick="stepIssue(1)" title="下一条 (→)">›</button><button class="ibtn" onclick="closeDrawer()" title="关闭 (Esc)">✕</button></div>
  <div class="dr-body">
   <div class="dr-left">
    <div class="cmp-top"><div class="seg">${[['side','并排对比'],['overlay','透明叠加'],['diff','实现稿']].map(x=>`<button class="${D.mode===x[0]?'on':''}" onclick="setMode('${x[0]}')">${x[1]}</button>`).join('')}</div>
     <label class="switch"><input type="checkbox" ${D.after?'checked':''} onchange="D.after=this.checked;renderDrawer(true)"><i></i>预览 AI 修复后</label></div>
    <div class="cmp-stage" id="cmpHost">${stage}${rng}</div>
    <div class="panel"><h5>设计偏差<span class="pill ${isOpen(i)?'red':'green'}">${isOpen(i)?'偏差':'已对齐'}</span></h5>
      <table class="meas"><thead><tr><th>属性</th><th>设计基准</th><th>实现稿</th><th>选择器</th></tr></thead><tbody><tr><td><b>${esc(m[0])}</b></td><td class="good num">${esc(m[1])}</td><td class="${isOpen(i)&&!D.after?'bad':'good'} num">${esc(isOpen(i)&&!D.after?m[2]:m[1])}</td><td><code>${esc(TGT_SEL[i.tgt]||i.tgt)}</code></td></tr></tbody></table></div>
    <div class="panel"><h5>代码补丁预览<span class="pill purple">AI 生成</span></h5><div class="diff" style="border-radius:0 0 12px 12px"><div class="f">${esc(i.file)}</div><div class="l d">- ${esc(i.del)}</div><div class="l a">+ ${esc(i.add)}</div></div></div>
   </div>
   <div class="dr-right">${right}</div>
  </div>`;
  observeAll(dr);
  requestAnimationFrame(()=>observeAll(dr));
  dr.querySelectorAll('.vpbox.main').forEach(b=>{b.__o={pins:true,markSel:true,click:true};layoutPins(b,b.__o)});
  bindShots(dr);
  if(D.mode==='overlay')applyCmp();
  if(keep){if(dr.querySelector('.dr-right'))dr.querySelector('.dr-right').scrollTop=sc;if(dr.querySelector('.dr-left'))dr.querySelector('.dr-left').scrollTop=sl}
}
function copyLoc(){const i=issue();const t=`${i.file}\n${i.meas[0]}: expected ${i.meas[1]} / actual ${i.meas[2]}`;copyText(t,'已复制定位信息')}
function copyText(t,msg){try{navigator.clipboard.writeText(t).then(()=>toast(msg),()=>fb())}catch(e){fb()}function fb(){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');toast(msg)}catch(e){toast('复制失败，请手动复制')}a.remove()}}
document.addEventListener('keydown',e=>{if(!$('drawer')||!$('drawer').classList.contains('show'))return;if(e.key==='Escape')closeDrawer();else if(e.key==='ArrowLeft'&&!/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))stepIssue(-1);else if(e.key==='ArrowRight'&&!/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))stepIssue(1)});
function dl(name,mime,txt){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:mime}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
function exportJSON(){const S=stats();dl((META.run_id||'UI走查验收报告')+'.json','application/json',JSON.stringify({run:META.run_id,title:META.title,verdict:S.verdict.t,score:S.score,gates:S.gates.map(g=>({name:g.name,rule:g.rule,value:g.txt,pass:g.pass})),signoff:SIGN,issues:ISSUES.map(i=>({id:i.id,page:(PAGES[i.pi]||{}).name,route:(PAGES[i.pi]||{}).route,priority:i.priority,dimension:DIMS[i.dim],title:i.title,status:i.status,expected:i.expected,actual:i.actual,fix:i.fix}))},null,2));toast('已导出 JSON 报告')}
function exportCSV(){const q=v=>'"'+String(v).replace(/"/g,'""')+'"';const rows=[['编号','优先级','页面','路由','平台','维度','问题','状态','实际表现','设计预期','修复建议']].concat(ISSUES.map(i=>[i.id,i.priority,(PAGES[i.pi]||{}).name,(PAGES[i.pi]||{}).route,(PAGES[i.pi]||{}).platform,DIMS[i.dim],i.title,i.status,i.actual,i.expected,i.fix]));dl('UI走查问题清单.csv','text/csv;charset=utf-8','\ufeff'+rows.map(r=>r.map(q).join(',')).join('\n'));toast('已导出问题 CSV（'+ISSUES.length+' 条）')}
function summaryText(){const S=stats();return `【AI UI 走查验收报告】${META.run_id||''}\n结论：${S.verdict.t}｜还原度 ${S.score}/100\n有效未修复 ${S.scored.length} 个（P0 ${S.by('P0')} / P1 ${S.by('P1')} / P2 ${S.by('P2')} / P3 ${S.by('P3')}），待确认 ${S.pending.length} 个不扣分\n门禁 ${S.passN}/${S.gates.length}\n${S.scored.filter(i=>i.priority==='P0'||i.priority==='P1').map(i=>'· ['+i.priority+'] '+(PAGES[i.pi]||{}).name+'：'+i.title).join('\n')}`}
function copySummary(){copyText(summaryText(),'已复制验收摘要')}
function renderConcl(S){
  const p1=S.open.filter(i=>i.priority==='P1'||i.priority==='P0');const worst=PAGES.map((p,i)=>({p,s:pageScore(i,false)})).sort((a,b)=>a.s-b.s).slice(0,3);
  const dimTop=DIMS.map((d,i)=>({d,n:S.open.filter(x=>x.dim===i).length})).sort((a,b)=>b.n-a.n)[0];
  $('conclTime').textContent='依据实时数据生成 · '+now();
  const rec=S.verdict.k==='ok'?'建议：<b>可以进入发布</b>，并保留本次基准截图。':'建议：<b>不通过，先补齐未覆盖画面，并修复全部 P0–P2</b>。';
  $('concl').innerHTML=`<h4>总体判断</h4><p>还原度 <b class="num">${S.score}</b>/100。判定顺序是覆盖、等级与数量、最后才是分数。当前门禁 <b>${S.passN}/${S.gates.length}</b> 项通过。${rec}</p>
  ${p1.length?`<div class="risk"><b>发布风险：</b>${p1.length} 个 P0/P1 未关闭 —— ${p1.slice(0,3).map(i=>esc((PAGES[i.pi]||{}).name)+'「'+esc(i.title)+'」').join('；')}${p1.length>3?' 等':''}。</div>`:''}
  <h4>关键发现</h4><ul>
   <li>问题集中在 <b>${dimTop.n?dimTop.d:'—'}</b> 维度（未关闭 ${dimTop.n} 个）。</li>
   <li>评分最低页面：${worst.map(w=>`${esc(w.p.name)}（${w.s}）`).join('、')||'—'}。</li>
   <li>待确认 <b>${S.pending.length}</b> 个，单独统计，不扣分。</li>
   <li>已关闭 <b>${S.closed}</b> 个问题（闭环率 ${ISSUES.length?Math.round(S.closed/ISSUES.length*100):0}%）。</li></ul>`;
}
function submitSign(){
  const v=(document.querySelector('input[name=so]:checked')||{}).value;const note=$('soNote').value.trim();const S=stats();
  if(v==='pass'&&S.verdict.k==='block'&&note.length<6){toast('当前门禁为「不通过」，强制通过必须填写至少 6 个字的放行理由');$('soNote').focus();return}
  SIGN={v,who:$('soWho').value,note,t:now()};save();addLog('验收签收：'+({pass:'通过',cond:'有条件通过',rej:'驳回'})[v]+'（'+SIGN.who+'）');renderAll();toast('签收已提交，报告顶部印章已更新');
}
function renderSign(){const s=$('signed');if(!s)return;if(SIGN){s.classList.add('show');s.innerHTML=`<b>✓ 已签收：${({pass:'通过 · 允许发布',cond:'有条件通过',rej:'驳回 · 修复后重新验收'})[SIGN.v]}</b><br>${esc(SIGN.who)} · ${esc(SIGN.t)}${SIGN.note?'<br>备注：'+esc(SIGN.note):''}`}else s.classList.remove('show')}
function resetDemo(){if(!confirm('将所有问题状态、操作记录与签收结果恢复为初始走查结果，确认重置？'))return;ISSUES.forEach(i=>i.status=i.status0);LOG=[];SIGN=null;try{localStorage.removeItem(LS)}catch(e){}$('soNote').value='';clearFilters();renderAll();toast('已重置为初始走查结果')}
function renderAll(){const S=stats();renderHero(S);renderGates(S);renderDist(S);renderPages();renderFix();renderConcl(S);renderSign();save();if($('drawer').classList.contains('show'))renderDrawer(true)}
function boot(){
  fillMeta();
  load();
  $('pgFilter').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;F.pageSeg=b.dataset.v;$('pgFilter').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));renderPages()});
  renderAll();
  const reveal=()=>document.querySelectorAll('.rv:not(.in)').forEach(x=>{const r=x.getBoundingClientRect();if(r.top<innerHeight*.96&&r.bottom>0)x.classList.add('in')});
  reveal();addEventListener('scroll',reveal,{passive:true});addEventListener('resize',reveal);
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.06});
  document.querySelectorAll('.rv').forEach(x=>io.observe(x));
  const links=[...document.querySelectorAll('.nav[data-sec]')];
  const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(l=>l.classList.toggle('active',l.dataset.sec===e.target.id))}),{rootMargin:'-30% 0px -60% 0px'});
  links.forEach(l=>spy.observe(document.getElementById(l.dataset.sec)));
}
boot();
