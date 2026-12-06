const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname, '..');
const content = fs.readFileSync(path.join(root,'site/assets/content.js'),'utf8');
const app = fs.readFileSync(path.join(root,'site/assets/app.js'),'utf8');
function setup({missing=false,noMeta=false,missingKey=false,blocked=false,stored=null}={}) {
  let value=stored, writes=0, warnings=[];
  const brand={dataset:{i18nAria:'brandlabel'},label:'Muratkhan, Home',setAttribute(k,v){this.label=v}};
  const buttons=['en','kk','ru'].map(lang=>({dataset:{lang},setAttribute(k,v){this.pressed=v},addEventListener(k,fn){this.click=fn}}));
  const selector={hidden:true}; const meta=noMeta?null:{}; const text={dataset:{i18n:'education'}};
  const document={documentElement:{lang:'en'},querySelectorAll(q){return q==='[data-lang]'?buttons:q==='[data-i18n]'?[text]:[brand]},querySelector(){return meta},getElementById(){return selector}};
  const ctx=vm.createContext({window:{},document,console:{warn(...args){warnings.push(args)}},localStorage:{getItem(){if(blocked)throw Error('blocked');return value},setItem(k,v){if(blocked)throw Error('blocked');value=v;writes++}}});
  if(!missing)vm.runInContext(content,ctx);
  if(missingKey)delete ctx.window.PORTFOLIO_CONTENT.kk.brandlabel;
  vm.runInContext(app,ctx);
  return {document,buttons,selector,brand,warnings,get writes(){return writes},get value(){return value}};
}
let n=0; function test(name,fn){fn();n++;console.log('PASS '+name)}
test('First visit does not write storage; selection writes once',()=>{let s=setup();assert.equal(s.writes,0);s.buttons[1].click();assert.equal(s.value,'kk');assert.equal(s.writes,1);assert.equal(s.document.documentElement.lang,'kk')});
test('Saved Russian restores without writing',()=>{let s=setup({stored:'ru'});assert.equal(s.document.documentElement.lang,'ru');assert.equal(s.writes,0)});
test('Invalid storage and blocked storage handled',()=>{assert.equal(setup({stored:'xx'}).document.documentElement.lang,'en');let s=setup({blocked:true});s.buttons[2].click();assert.equal(s.document.documentElement.lang,'ru')});
test('Missing meta and label handled without exception',()=>{let s=setup({noMeta:true,missingKey:true});s.buttons[1].click();assert.equal(s.document.documentElement.lang,'kk');assert.notEqual(s.brand.label,'undefined');assert.ok(s.warnings.length);assert.equal(s.selector.hidden,false)});
test('Missing dictionary warns and retains hidden switcher',()=>{let s=setup({missing:true});assert.ok(s.warnings.length);assert.equal(s.selector.hidden,true)});
test('Localized accessible logo name',()=>{let s=setup();s.buttons[1].click();assert.equal(s.brand.label,'Muratkhan, Басты бет');s.buttons[2].click();assert.equal(s.brand.label,'Muratkhan, Главная')});
console.log(`${n} logic tests passed (mock DOM/storage, not browser tests).`);
