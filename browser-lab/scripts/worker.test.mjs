import { test } from 'node:test';
import assert from 'node:assert/strict';
import app from '../dist/server/index.js';

const request=(path,init)=>app.fetch(new Request('https://example.test'+path,init));
test('lesson page has the WebContainer isolation headers and live controls', async()=>{
  const r=await request('/');
  assert.equal(r.status,200);
  assert.equal(r.headers.get('cross-origin-opener-policy'),'same-origin');
  assert.equal(r.headers.get('cross-origin-embedder-policy'),'require-corp');
  // StackBlitz's cross-origin bootstrap needs the referring site origin.
  assert.equal(r.headers.get('referrer-policy'),'strict-origin-when-cross-origin');
  assert.match(await r.text(), /Run Python/);
});
test('course endpoint has all 44 lessons and both runtime modes are present',async()=>{
  const c=await (await request('/course.json')).json();
  assert.equal(c.length,44);
  assert.equal(c[43].id,44);
  const js=await (await request('/app.mjs')).text();
  assert.match(js,/WebContainer\.boot/);
  assert.match(js,/new Worker\('\/python-worker.js'\)/);
});
test('unsupported routes and methods do not execute code',async()=>{
  assert.equal((await request('/nonexistent')).status,404);
  assert.equal((await request('/',{method:'POST'})).status,405);
  assert.equal(await (await request('/',{method:'HEAD'})).text(),'');
});
