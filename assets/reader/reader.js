'use strict';
(() => {
const $ = s => document.querySelector(s);
const chapters = [...document.querySelectorAll('.chapter')];
const hubs = [...document.querySelectorAll('.hub')];
const keys = new Set(chapters.map(c=>c.id));
let saved;
try {saved = JSON.parse(localStorage.getItem('phasekeep-reader-v2') || '{}');} catch {saved = {};}
if (!saved || typeof saved !== 'object' || Array.isArray(saved)) saved = {};
let state = {theme:saved.theme==='light'?'light':'dark',size:[18,20,22].includes(saved.size)?saved.size:18,
 bookmarks:Array.isArray(saved.bookmarks)?saved.bookmarks.filter(x=>keys.has(x)):[],
 completed:Array.isArray(saved.completed)?saved.completed.filter(x=>keys.has(x)):[],
 last:keys.has(saved.last)?saved.last:chapters[0].id, positions:saved.positions&&typeof saved.positions==='object'?saved.positions:{}};
let current = chapters[0], active = '', navigationPositionLocked=false, continuous = new URLSearchParams(location.search).get('view')==='all';
const persist=()=>{try{localStorage.setItem('phasekeep-reader-v2',JSON.stringify(state));}catch{}};
const applyPrefs=()=>{document.documentElement.dataset.theme=state.theme;document.documentElement.style.setProperty('--reader-size',state.size+'px');$('#font-size').value=String(state.size);$('#theme').textContent=state.theme==='dark'?'Light theme':'Dark theme';$('#theme').setAttribute('aria-label','Switch to '+(state.theme==='dark'?'light':'dark')+' theme');};
applyPrefs();
function savePosition(){if(keys.has(active)&&!navigationPositionLocked){state.positions[active]=Math.max(0,window.scrollY);persist();}}
function updateProgress(){
 $('#progress').value=state.completed.length;
 $('#progress-label').textContent=`${state.completed.length} of ${chapters.length} chapters completed`;
 $('#resume').href='#'+state.last;
 $('#resume').textContent='Resume: '+chapters.find(c=>c.id===state.last).dataset.title;
 $('#bookmark').setAttribute('aria-pressed',String(state.bookmarks.includes(current.id)));
 $('#bookmark').textContent=state.bookmarks.includes(current.id)?'Bookmarked':'Bookmark';
 $('#complete').setAttribute('aria-pressed',String(state.completed.includes(current.id)));
 $('#complete').textContent=state.completed.includes(current.id)?'Completed':'Mark complete';
}
function filter(){
 const q=$('#search').value.toLocaleLowerCase().trim(), tag=$('#evidence-filter').value;
 let n=0;
 document.querySelectorAll('.catalog-entry').forEach(row=>{
  const chapter=chapters.find(c=>c.id===row.dataset.chapter);
  const text=chapter.textContent;
  const show=(!q||text.toLocaleLowerCase().includes(q))&&(!tag||new RegExp('\\b'+tag+'\\b').test(text))&&(!$('#bookmarks-only').checked||state.bookmarks.includes(chapter.id));
  row.hidden=!show;if(show)n++;
 });
 $('#result-count').textContent=n+' of '+chapters.length+' chapters'+(n===0?' — try a different search or filter.':'');
}
function context(chapter){
 const panel=$('#context-content');panel.replaceChildren();
 const heading=document.createElement('h3');heading.textContent=chapter?'In this chapter':'A useful next step';panel.append(heading);
 if(chapter){
  const list=document.createElement('ul');
  [...chapter.querySelectorAll('h2[id]')].slice(0,9).forEach(h=>{const li=document.createElement('li'),a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;li.append(a);list.append(li);});panel.append(list);
 }else{const p=document.createElement('p');p.textContent='Change a variable in a lab, then follow the chapter links to understand the model and its limits.';panel.append(p);}
}
function route(){
 clearTimeout(scrollTimer);
 let hash;try{hash=decodeURIComponent(location.hash.slice(1));}catch{hash='discover';}
 let target=document.getElementById(hash||(continuous?chapters[0].id:'discover'));
 const ch=target?.closest('.chapter');
 let hub=target?.closest('.hub');
 if(!ch&&!hub){hub=$('#discover');target=hub;}
 active=ch?ch.id:hub.id;
 navigationPositionLocked=false;
 hubs.forEach(h=>h.hidden=h!==hub);
 chapters.forEach(c=>c.hidden=!ch||(!continuous&&c!==ch));
 $('#chapter-tools').hidden=!ch;
 $('#reader-bottom').hidden=!ch;
 if(ch){current=ch;state.last=ch.id;$('#chapters').value=ch.id;const i=chapters.indexOf(ch);for(const id of ['prev','prev-bottom'])$('#'+id).disabled=i===0;for(const id of ['next','next-bottom'])$('#'+id).disabled=i===chapters.length-1;$('#position').textContent=`${i+1} / ${chapters.length} · ${ch.dataset.title}`;}
 $('#continuous').checked=continuous;
 const primary=ch?'library':(active.startsWith('lab-')?'learn':active);
 document.querySelectorAll('.primary-nav a').forEach(a=>{if(a.hash==='#'+primary)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
 document.title=(ch?ch.dataset.title:(hub.querySelector('h1')?.textContent||'PhaseKeep'))+' · PhaseKeep';
 if(matchMedia('(max-width:760px)').matches){document.body.classList.add('nav-closed');$('#menu-toggle').setAttribute('aria-expanded','false');}
 context(ch);updateProgress();filter();persist();
 if(ch&&target!==ch){let ancestor=target.parentElement;while(ancestor&&ancestor!==ch){if(ancestor.tagName==='DETAILS')ancestor.open=true;ancestor=ancestor.parentElement;}}
 requestAnimationFrame(()=>{if(ch&&target!==ch)target.scrollIntoView();else if(ch&&Number.isFinite(state.positions[ch.id]))window.scrollTo(0,state.positions[ch.id]);else window.scrollTo(0,0);});
 document.dispatchEvent(new CustomEvent('reader-route',{detail:{active}}));
}
$('#menu-toggle').addEventListener('click',()=>{const opening=document.body.classList.contains('nav-closed');if(opening){savePosition();navigationPositionLocked=true;}else navigationPositionLocked=false;const closed=document.body.classList.toggle('nav-closed');$('#menu-toggle').setAttribute('aria-expanded',String(!closed));});
$('#theme').addEventListener('click',()=>{state.theme=state.theme==='dark'?'light':'dark';applyPrefs();persist();});
$('#font-size').addEventListener('change',()=>{state.size=Number($('#font-size').value);applyPrefs();persist();});
function go(hash){savePosition();history.pushState(null,'',hash);route();}
$('#chapters').addEventListener('change',()=>go('#'+$('#chapters').value));
for(const [id,step] of [['prev',-1],['next',1],['prev-bottom',-1],['next-bottom',1]])$('#'+id).addEventListener('click',()=>{const ch=chapters[chapters.indexOf(current)+step];if(ch)go('#'+ch.id);});
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&!a.classList.contains('skip')&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&e.button===0){e.preventDefault();go(a.getAttribute('href'));}});
$('.skip').addEventListener('click',e=>{e.preventDefault();$('#reading').focus();$('#reading').scrollIntoView();});
for(const [id,key] of [['bookmark','bookmarks'],['complete','completed']])$('#'+id).addEventListener('click',()=>{state[key]=state[key].includes(current.id)?state[key].filter(x=>x!==current.id):[...state[key],current.id];persist();updateProgress();filter();});
$('#continuous').addEventListener('change',()=>{continuous=$('#continuous').checked;const url=new URL(location.href);if(continuous)url.searchParams.set('view','all');else url.searchParams.delete('view');history.replaceState(null,'',url);route();});
$('#search').addEventListener('input',filter);$('#evidence-filter').addEventListener('change',filter);$('#bookmarks-only').addEventListener('change',filter);
addEventListener('hashchange',route);addEventListener('popstate',()=>{continuous=new URLSearchParams(location.search).get('view')==='all';route();});
addEventListener('pagehide',savePosition);
let scrollTimer;addEventListener('scroll',()=>{clearTimeout(scrollTimer);scrollTimer=setTimeout(savePosition,250);},{passive:true});
document.addEventListener('keydown',e=>{if(e.altKey&&['ArrowLeft','ArrowRight'].includes(e.key)&&keys.has(active)&&!['INPUT','SELECT','TEXTAREA'].includes(e.target.tagName)){e.preventDefault();$('#'+(e.key==='ArrowLeft'?'prev':'next')).click();}});
// Optional mathematical depth is added only around explicitly marked legacy boxes.
document.querySelectorAll('.chapter .box.deeper').forEach(box=>{const d=document.createElement('details'),s=document.createElement('summary');s.textContent='Mathematical detail';d.className='technical';box.before(d);d.append(s,box);});
route();
})();
