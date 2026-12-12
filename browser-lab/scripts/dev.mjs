import { createServer } from 'node:http';
import app from '../dist/server/index.js';
const args=process.argv.slice(2);
const port=Number(process.env.PORT||args[args.indexOf('--port')+1]||8787)||8787;
createServer(async(req,res)=>{
  const response=await app.fetch(new Request('http://localhost:'+port+req.url,{method:req.method}));
  res.writeHead(response.status,Object.fromEntries(response.headers));
  res.end(Buffer.from(await response.arrayBuffer()));
}).listen(port,'0.0.0.0',()=>console.log('Listening on '+port));
