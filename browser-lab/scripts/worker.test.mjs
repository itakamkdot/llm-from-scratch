import { test } from 'node:test';
import assert from 'node:assert/strict';
import app from '../dist/server/index.js';

const request=(path,init)=>app.fetch(new Request('https://example.test'+path,init));
test('lesson page has a direct Python run button and no runtime selector', async()=>{
  const r=await request('/');
  assert.equal(r.status,200);
  assert.match(await r.text(), /Run Python/);
  assert.doesNotMatch(await (await request('/')).text(), /WebContainer|id="mode"/);
});
test('all 44 lessons use the browser worker, with no alternate runner',async()=>{
  const c=await (await request('/course.json')).json();
  assert.equal(c.length,44);
  assert.equal(c[43].id,44);
  const js=await (await request('/app.mjs')).text();
  assert.match(js,/new Worker\('\/python-worker.js'\)/);
  assert.doesNotMatch(js,/WebContainer|stackblitz|run-in-container/);
  assert.equal((await request('/run-in-container.mjs')).status,404);
});
test('unsupported routes and methods do not execute code',async()=>{
  assert.equal((await request('/nonexistent')).status,404);
  assert.equal((await request('/',{method:'POST'})).status,405);
  assert.equal(await (await request('/',{method:'HEAD'})).text(),'');
});
