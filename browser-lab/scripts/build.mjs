import { readFile, mkdir, writeFile, copyFile } from 'node:fs/promises';
const names=['index.html','style.css','app.mjs','python-worker.js','course.json'];
const values=await Promise.all(names.map(n=>readFile(n==='course.json'?n:'web/'+n,'utf8')));
const course=JSON.parse(values.at(-1));
if (course.length!==44 || !course.every((l,i)=>l.id===i+1 && ['title','group','pdf','source'].every(k=>typeof l[k]==='string'&&l[k]) && /^docs\/lesson_[\w-]+\.pdf$/.test(l.pdf) && l.source.startsWith('lessons/lesson_'+String(l.id).padStart(2,'0')+'_') && /^lessons\/lesson_\w+\.py$/.test(l.source) && l.runnable===[2,39].includes(l.id) && !('code' in l))) {
  throw new Error('Expected 44 complete, ordered lessons.');
}
const assets=Object.fromEntries(names.map((n,i)=>[n,values[i]]));
const router=(await readFile('worker/router.mjs','utf8')).replace(
  "import assets from './assets.mjs';",
  'const assets = '+JSON.stringify(assets)+';'
);
await mkdir('dist/server',{recursive:true});
await mkdir('dist/.openai',{recursive:true});
await writeFile('dist/server/index.js',router);
try {
  await copyFile('.openai/hosting.json','dist/.openai/hosting.json');
} catch (error) {
  if (error.code !== 'ENOENT') throw error;
}
