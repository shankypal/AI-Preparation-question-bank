const {JSDOM}=require('../.design-check/node_modules/jsdom'),assert=require('node:assert/strict'),html=require('fs').readFileSync('AI-Interview-Bank.html','utf8')
let win,d,$=x=>d.querySelector(x),click=x=>$(x).click(),key='ai-interview-study-v1'
function open(data,blocked=false){
win=new JSDOM(html,{url:blocked?'file:///AI.html':'https://local.test',runScripts:'dangerously',beforeParse(w){w.scrollTo=()=>{};if(data)w.localStorage.setItem(key,data)}}).window;d=win.document;assert.match($('#count').textContent,/2,294/)}
open()
for(let b of [1,2,4])click('[data-bit="'+b+'"]')
click('#dash');assert.equal(d.querySelectorAll('#grid button').length,17)
click('[data-domain="7"]');click('#interview');$('#amount').value=3;click('#start')
const get=()=>win.localStorage.getItem(key)
assert.equal(new Set(JSON.parse(get()).mock.ids).size,3)
click('#reveal');click('#again')
open(get());click('#interview');assert.match($('#mock').textContent,/Question 2 of 3/)
for(let i=0;i<2;i++){click('#reveal');click('#good')}
assert.equal(JSON.parse(get()).history[0][1],2)
click('#redo');assert.equal(d.querySelectorAll('.card').length,2)
click('.card [data-bit="4"]');assert.equal(d.querySelectorAll('.card').length,1)
click('[data-mode="1"]');assert.equal(d.querySelectorAll('.card').length,1)
click('[data-mode="2"]');assert.equal(d.querySelectorAll('.card').length,3)
open(null,true);assert.match($('#storage').textContent,/temporary/);click('[data-bit="1"]')
console.log('passed')
