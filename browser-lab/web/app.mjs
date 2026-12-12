const $=id=>document.getElementById(id);
const editor=$('editor'), output=$('output'), status=$('status'), mode=$('mode');
const upstream='https://github.com/javixeneize/llm-from-scratch';
const wcApi='https://cdn.jsdelivr.net/npm/@webcontainer/api@1.6.4/dist/index.js';
const pyBase='https://cdn.jsdelivr.net/npm/pyodide@0.27.7/';
const wsBase='https://cdn.jsdelivr.net/npm/ws@8.18.3/';
const pyFiles=['pyodide.mjs','pyodide.asm.js','pyodide.asm.wasm','python_stdlib.zip','pyodide-lock.json'];
const wsFiles=['package.json','index.js','wrapper.mjs','lib/buffer-util.js','lib/constants.js','lib/event-target.js','lib/extension.js','lib/limiter.js','lib/permessage-deflate.js','lib/receiver.js','lib/sender.js','lib/stream.js','lib/subprotocol.js','lib/validation.js','lib/websocket-server.js','lib/websocket.js'];
const isolation=new URLSearchParams(location.search).get('isolation')==='credentialless'?'credentialless':'require-corp';
const errorText=e=>e instanceof Error?e.message:String(e);
function readLocal(key,fallback){
  try{return JSON.parse(localStorage.getItem('llm-lab:'+key))??fallback;}catch{return fallback;}
}
function writeLocal(key,value){
  try{localStorage.setItem('llm-lab:'+key,JSON.stringify(value));}catch{}
}
let completed=new Set(readLocal('complete',[]));
let drafts=readLocal('drafts',{});
let course=[], current, active, wc, boot, cachedTree;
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
  mode.disabled=value;
}
function stopRun(showMessage){
  if(!active)return;
  const job=active;active=null;
  clearTimeout(job.timer);
  job.process?.kill();
  job.worker?.terminate();
  if(showMessage){print('\n[Stopped]\n');setStatus('Stopped');}
  busy(false);
}
function deadline(promise,ms,message){
  let timer;
  return Promise.race([promise,new Promise((_,re)=>{timer=setTimeout(()=>re(Error(message)),ms);})]).finally(()=>clearTimeout(timer));
}
async function bytes(url){
  const r=await fetch(url,{mode:'cors',credentials:'omit',signal:AbortSignal.timeout(35000)});
  if(!r.ok)throw Error('Runtime asset failed to load ('+r.status+'): '+new URL(url).pathname.split('/').at(-1));
  return new Uint8Array(await r.arrayBuffer());
}
function add(tree,path,contents){
  const parts=path.split('/'), filename=parts.pop();
  for(const part of parts){tree[part]??={directory:{}};tree=tree[part].directory;}
  tree[filename]={file:{contents}};
}
async function prepareTree(){
  const tree={};
  await Promise.all([
    ...pyFiles.map(f=>bytes(pyBase+f).then(v=>add(tree,'python/'+f,v))),
    ...wsFiles.map(f=>bytes(wsBase+f).then(v=>add(tree,'node_modules/ws/'+f,v))),
    bytes(new URL('/run-in-container.mjs',location.href)).then(v=>add(tree,'run-in-container.mjs',v))
  ]);
  return tree;
}
function initContainer(){
  if(wc)return Promise.resolve(wc);
  if(boot)return boot;
  if(!crossOriginIsolated||typeof SharedArrayBuffer!=='function'){
    return Promise.reject(Error('This tab is not cross-origin isolated. Open the site directly in a supported browser.'));
  }
  boot=(async()=>{
    const {WebContainer}=await import(wcApi);
    let container;
    try{
      container=await WebContainer.boot({coep:isolation,workdirName:'llm-lab'});
      cachedTree??=prepareTree().catch(e=>{cachedTree=null;throw e;});
      await container.mount(await cachedTree);
      wc=container;
      return wc;
    }catch(e){
      container?.teardown();
      throw e;
    }
  })().finally(()=>{boot=null;});
  return boot;
}
async function runContainer(job,code,timeout){
  setStatus('Starting WebContainer…');
  const c=await deadline(initContainer(),timeout,'WebContainer did not start within '+(timeout/1000)+' seconds.');
  if(active!==job)return null;
  await c.fs.writeFile('experiment.py',code);
  if(active!==job)return null;
  const proc=await c.spawn('node',['run-in-container.mjs']);
  if(active!==job){proc.kill();return null;}
  job.process=proc;
  let pending='', started=false;
  function line(value){
    if(value.trim()==='[[python-ready]]'&&!started){started=true;if(active===job)setStatus('Running · WebContainer');}
    else if(active===job)print(value);
  }
  const drain=proc.output.pipeTo(new WritableStream({write(chunk){
    pending+=chunk;let index;
    while((index=pending.indexOf('\n'))!==-1){line(pending.slice(0,index+1));pending=pending.slice(index+1);}
    if(pending.length>1024){line(pending);pending='';}
  }})).catch(()=>{});
  const exit=await proc.exit;await drain;if(pending)line(pending);
  if(active!==job)return null;
  if(!started)throw Error('Python could not start in the WebContainer.');
  return {exit, runtime:'WebContainer'};
}
function runWorker(job,code){
  setStatus('Loading Python worker…');
  return new Promise(resolve=>{
    const w=new Worker('/python-worker.js'); job.worker=w;
    const end=(exit,error)=>{w.terminate();resolve({exit,error,runtime:'Python worker'});};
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
  const code=editor.value, plan=mode.value;
  const job={lesson:current.id};
  active=job;busy(true);output.textContent='';
  job.timer=setTimeout(()=>{
    if(active===job){stopRun(false);print('\n[Run timed out]\n');setStatus('Timed out');}
  },90000);
  try{
    let result;
    if(plan!=='worker'){
      try{result=await runContainer(job,code,plan==='auto'?18000:50000);}
      catch(e){
        if(active!==job)return;
        const reason=errorText(e);
        if(plan==='wc')throw e;
        output.textContent='';
        print('WebContainer unavailable: '+reason+'\nUsing the browser Python worker.\n\n');
      }
    }
    if(active!==job)return;
    result??=await runWorker(job,code);
    if(active!==job)return;
    if(result.error)print(result.error+'\n');
    if(!output.textContent)print('(No output.)\n');
    setStatus((result.exit===0?'Finished':'Error')+' · '+result.runtime);
    $('runtime').textContent=result.runtime+(result.runtime==='Python worker'?' · fallback':' · Python');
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
