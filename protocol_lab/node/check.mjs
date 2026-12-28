import {spawn} from "node:child_process";
import {createInterface} from "node:readline";
import assert from "node:assert/strict";
import {once} from "node:events";

const child=spawn(process.execPath,["--import","./fixture.mjs","stock.js"],{
  stdio:["pipe","pipe","inherit"], env:{...process.env,STOCK_ORIGIN:"https://stock.example",STOCK_TOKEN:"fixture"}
});
const lines=createInterface({input:child.stdout});
const timer=setTimeout(()=>{child.kill();process.exitCode=1},12000);
let id=0;
async function request(method,params={}) {
  const meta={"io.modelcontextprotocol/protocolVersion":"2026-07-28",
              "io.modelcontextprotocol/clientCapabilities":{},
              "io.modelcontextprotocol/clientInfo":{name:"fixture",version:"1"}};
  const response=once(lines,"line");
  child.stdin.write(JSON.stringify({jsonrpc:"2.0",id:++id,method,params:{...params,_meta:meta}})+"\n");
  const r=JSON.parse((await response)[0]);
  assert.equal(r.id,id);
  assert.equal(r.result?.resultType,"complete",JSON.stringify(r));
  return r.result;
}
try {
  await request("server/discover");
  assert.equal((await request("tools/list")).tools[0].name,"inventory");
  const r=await request("tools/call",{name:"inventory",arguments:{sku:"P1"}});
  assert.equal(JSON.parse(r.content[0].text).available,3);
  console.log("TypeScript stdio list + call passed");
} finally {
  clearTimeout(timer); child.stdin.end(); child.kill();
}
