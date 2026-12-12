const $=id=>document.getElementById(id);
const editor=$('editor'), output=$('output'), status=$('status');
const upstream='https://github.com/javixeneize/llm-from-scratch';
const revision='b1e7d3f19f41df1c6e437c73a015fd6d97c00386';
const raw='https://raw.githubusercontent.com/javixeneize/llm-from-scratch/'+revision+'/';
const upstreamCode=new Map();
let fetchController, displayedSource=null;
const errorText=e=>e instanceof Error?e.message:String(e);
function readLocal(key,fallback){
  try{return JSON.parse(localStorage.getItem('llm-original-v1:'+key))??fallback;}catch{return fallback;}
}
function writeLocal(key,value){
  try{localStorage.setItem('llm-original-v1:'+key,JSON.stringify(value));}catch{}
}
let completed=new Set(readLocal('complete',[]));
let drafts=readLocal('drafts',{});
let course=[], current, active;
const narrow=matchMedia('(max-width:760px)');
if(narrow.matches)$('nav').open=false;

function setStatus(message){ status.textContent=message; }
function print(text){
  if(output.textContent.length>=18000)return;
  output.textContent+=String(text).slice(0,18000-output.textContent.length);
  if(output.textContent.length===18000)output.textContent+='\n[Output capped]';
  output.scrollTop=output.scrollHeight;
}
function choice(){
  return Number(location.hash.match(/^#lesson-(\d+)$/)?.[1])||readLocal('selected',2);
}
const hash=n=>'#lesson-'+String(n).padStart(2,'0');
function rebuild(){
  const nav=$('outline'), q=$('search').value.trim().toLowerCase();
  nav.replaceChildren();
  let group, count=0;
  for(const l of course){
    if(![l.title,l.group,String(l.id).padStart(2,'0')].some(s=>s.toLowerCase().includes(q)))continue;
    if(group!==l.group){group=l.group;const h=document.createElement('h2');h.textContent=group;nav.append(h);}
    const link=document.createElement('a');link.href=hash(l.id);
    if(current?.id===l.id)link.setAttribute('aria-current','page');
    const num=document.createElement('span');num.className='number';num.textContent=String(l.id).padStart(2,'0');
    const name=document.createElement('span');name.textContent=l.title;
    link.append(num,name);
    if(completed.has(l.id)){const tick=document.createElement('span');tick.className='done';tick.textContent='✓';tick.ariaLabel='completed';link.append(tick);}
    nav.append(link);count++;
  }
  if(!count){const p=document.createElement('p');p.textContent='No matching lessons.';nav.append(p);}
  const runnable=course.filter(l=>l.runnable);
  const n=runnable.filter(l=>completed.has(l.id)).length;
  $('tally').textContent=n+' / '+runnable.length+' runnable';
  $('progress').max=runnable.length||2;
  $('progress').value=n;
}
async function show(id){
  stopRun(false);
  fetchController?.abort();
  const controller=new AbortController();
  fetchController=controller;
  current=course.find(l=>l.id===id)||course[0];
  displayedSource=null;
  if(!current)return;
  const lesson=current, n=lesson.id, number=String(n).padStart(2,'0');
  writeLocal('selected',n);
  $('crumb').textContent='LESSON '+number+' / '+course.length+' · '+lesson.group.toUpperCase();
  $('title').textContent=lesson.title;
  $('concept').textContent='Source: the unmodified Python file from the original course.';
  $('compatibility').textContent=lesson.runnable?'Runs in this browser':'Read only · requires PyTorch';
  $('exercise').textContent=lesson.runnable
    ?'Run the original file as-is, or edit it and use Reset code to restore the original.'
    :'This file uses PyTorch, which is not available in this browser runner. You can read the original code and PDF; execution is disabled.';
  $('pdf').href=upstream+'/blob/'+revision+'/'+lesson.pdf;
  $('source').href=upstream+'/blob/'+revision+'/'+lesson.source;
  $('filename').textContent=lesson.source.split('/').at(-1);
  editor.value='';
  editor.placeholder='Loading the original file from GitHub…';
  editor.readOnly=true;
  output.textContent=lesson.runnable?'Run the original file to see its output here.':'This lesson is not runnable with the browser Python worker.';
  $('prev').disabled=n<=1;
  $('next').disabled=n>=course.length;
  $('run').disabled=true;
  $('reset').disabled=true;
  setStatus('Loading source…');
  rebuild();
  try {
    let code=upstreamCode.get(n);
    if(code===undefined){
      const request=await fetch(raw+lesson.source,{
        credentials:'omit',
        signal:AbortSignal.any([controller.signal,AbortSignal.timeout(15000)])
      });
      if(!request.ok)throw new Error('GitHub returned '+request.status+'.');
      code=await request.text();
      upstreamCode.set(n,code);
    }
    if(fetchController!==controller)return;
    displayedSource=code;
    editor.placeholder='';
    editor.value=lesson.runnable?(drafts[n]??code):code;
    editor.readOnly=!lesson.runnable;
    $('run').disabled=!lesson.runnable;
    $('reset').disabled=!lesson.runnable;
    setStatus(lesson.runnable?'Ready':'Read only');
  }catch(e){
    if(fetchController!==controller)return;
    editor.placeholder='Could not load the original file.';
    setStatus('Source unavailable');
    output.textContent='Could not load the original file from GitHub. Reload to retry, or follow the original Python link below.';
  }
}
function navigate(id){
  if(narrow.matches)$('nav').open=false;
  location.hash=hash(id);
  $('lesson').focus({preventScroll:true});
  window.scrollTo(0,0);
}
$('outline').addEventListener('click',e=>{
  if(e.target.closest('a[href^="#lesson-"]')&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey){
    e.preventDefault();navigate(Number(e.target.closest('a').hash.slice(8)));
  }
});
window.addEventListener('hashchange',()=>show(choice()));
$('search').addEventListener('input',rebuild);
$('prev').onclick=()=>navigate(current.id-1);
$('next').onclick=()=>navigate(current.id+1);
editor.addEventListener('input',()=>{
  if(!current?.runnable||displayedSource===null)return;
  drafts[current.id]=editor.value;writeLocal('drafts',drafts);
});
editor.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();startRun();}
});
$('reset').onclick=()=>{
  if(!current?.runnable||displayedSource===null)return;
  delete drafts[current.id];writeLocal('drafts',drafts);editor.value=displayedSource;
};
$('stop').onclick=()=>stopRun(true);
$('run').onclick=startRun;

function busy(value){
  $('run').disabled=value||!current?.runnable||displayedSource===null;
  $('stop').disabled=!value;
}
function stopRun(showMessage){
  if(!active)return;
  const job=active;active=null;
  clearTimeout(job.timer);
  job.cancel?.();
  if(showMessage){print('\n[Stopped]\n');setStatus('Stopped');}
  busy(false);
}
function runWorker(job,code,filename){
  setStatus('Loading Python worker…');
  return new Promise(resolve=>{
    const w=new Worker('/python-worker.js');
    const end=(exit,error)=>{w.terminate();resolve({exit,error});};
    job.cancel=()=>end(1);
    w.onmessage=({data})=>{
      if(active!==job)return;
      if(data.type==='ready')setStatus('Running · Python worker');
      if(data.type==='output')print(data.value);
      if(data.type==='done')end(data.code);
      if(data.type==='error')end(1,data.value);
    };
    w.onerror=e=>end(1,e.message||'The browser did not load the Python worker.');
    w.postMessage({code,filename});
  });
}
async function startRun(){
  if(active||!current?.runnable||displayedSource===null)return;
  const code=editor.value;
  const job={lesson:current.id};
  active=job;busy(true);output.textContent='';
  job.timer=setTimeout(()=>{
    if(active===job){stopRun(false);print('\n[Run timed out]\n');setStatus('Timed out');}
  },90000);
  try{
      const result=await runWorker(job,code,current.source.split('/').at(-1));
    if(active!==job)return;
    if(result.error)print(result.error+'\n');
    if(!output.textContent)print('(No output.)\n');
    setStatus((result.exit===0?'Finished':'Error')+' · Python worker');
    $('runtime').textContent='Python · on this device';
    if(result.exit===0){completed.add(job.lesson);writeLocal('complete',[...completed]);rebuild();}
  }catch(e){
    if(active!==job)return;
    print(errorText(e)+'\n');
    setStatus('Could not start');
  }finally{
    if(active===job){clearTimeout(job.timer);active=null;busy(false);}
  }
}
$('run').disabled=true;
try{
  const r=await fetch('/course.json');
  if(!r.ok)throw Error('Course content could not be loaded.');
  course=await r.json();
  show(choice());
}catch(e){
  $('title').textContent='Could not load the course';
  $('concept').textContent=errorText(e)+' Refresh the page to try again.';
}
