const $=id=>document.getElementById(id);
const editor=$('editor'), output=$('output'), status=$('status');
const upstream='https://github.com/javixeneize/llm-from-scratch';
const errorText=e=>e instanceof Error?e.message:String(e);
function readLocal(key,fallback){
  try{return JSON.parse(localStorage.getItem('llm-lab:'+key))??fallback;}catch{return fallback;}
}
function writeLocal(key,value){
  try{localStorage.setItem('llm-lab:'+key,JSON.stringify(value));}catch{}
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
  return Number(location.hash.match(/^#lesson-(\d+)$/)?.[1])||readLocal('selected',1);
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
  const n=course.filter(l=>completed.has(l.id)).length;
  $('tally').textContent=n+' / '+course.length;
  $('progress').max=course.length||44;
  $('progress').value=n;
}
function show(id){
  stopRun(false);
  current=course.find(l=>l.id===id)||course[0];
  if(!current)return;
  const n=current.id, number=String(n).padStart(2,'0');
  writeLocal('selected',n);
  $('crumb').textContent='LESSON '+number+' / '+course.length+' · '+current.group.toUpperCase();
  $('title').textContent=current.title;
  $('concept').textContent=current.concept;
  $('exercise').textContent=current.task;
  $('pdf').href=upstream+'/blob/main/'+current.pdf;
  $('filename').textContent='lesson_'+number+'.py';
  editor.value=drafts[n]??current.code;
  output.textContent='Run the code to see its output here.';
  $('prev').disabled=n<=1;
  $('next').disabled=n>=course.length;
  $('run').disabled=false;setStatus('Ready');rebuild();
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
  if(!current)return;
  drafts[current.id]=editor.value;writeLocal('drafts',drafts);
});
editor.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();startRun();}
});
$('reset').onclick=()=>{
  if(!current)return;
  delete drafts[current.id];writeLocal('drafts',drafts);editor.value=current.code;
};
$('stop').onclick=()=>stopRun(true);
$('run').onclick=startRun;

function busy(value){
  $('run').disabled=value;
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
function runWorker(job,code){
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
    w.postMessage({code});
  });
}
async function startRun(){
  if(active||!current)return;
  const code=editor.value;
  const job={lesson:current.id};
  active=job;busy(true);output.textContent='';
  job.timer=setTimeout(()=>{
    if(active===job){stopRun(false);print('\n[Run timed out]\n');setStatus('Timed out');}
  },90000);
  try{
      const result=await runWorker(job,code);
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
