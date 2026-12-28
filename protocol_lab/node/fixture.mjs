import assert from "node:assert/strict";
globalThis.fetch=async (url,options)=>{
  assert.equal(url.href,"https://stock.example/v1/stock/P1");
  assert.equal(options.headers.Authorization,"Bearer fixture");
  return Response.json({sku:"P1",available:3});
};
