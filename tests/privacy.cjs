const {JSDOM}=require('jsdom');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const source=fs.readFileSync('privacidad-preferencias.js','utf8');
const config=fs.readFileSync('privacidad-config.js','utf8');
const KEY='ih-privacy-v2';
function page(prefs){
  const dom=new JSDOM('<!doctype html><html><head></head><body><button data-privacy-open>Preferencias</button><iframe data-map-src="https://maps.google.com/maps?q=test"></iframe><div class="map-consent"></div></body></html>',{url:'https://inversioneshernandezrd.com/',runScripts:'outside-only'});
  const w=dom.window;
  if(prefs)w.localStorage.setItem(KEY,JSON.stringify(prefs));
  w.eval(config);w.eval(source);
  return w;
}
const click=(w,s)=>w.document.querySelector(s).click();
const tags=w=>w.document.querySelectorAll('script[data-ih-analytics]').length;
const valid=extra=>({version:2,rememberTheme:false,analytics:false,external:false,expires:Date.now()+60000,...extra});
let w=page();
assert.equal(tags(w),0,'No tracker before consent');
assert.equal(w.document.querySelector('iframe').getAttribute('src'),null,'No map before consent');
assert.equal(w.document.querySelector('#privacy-analytics').checked,false);
click(w,'[data-privacy-open]');
assert.equal(w.document.querySelector('#privacy-theme').checked,false,'Theme persistence is opt-in');
click(w,'[data-reject]');
assert.equal(tags(w),0,'Reject never injects tracker');
assert.equal(JSON.parse(w.localStorage.getItem(KEY)).analytics,false);
click(w,'[data-accept]');
assert.equal(tags(w),1,'Accept inserts one tracker');
assert.match(w.document.querySelector('script').src,/gtm\.js\?id=GTM-W37WQ2SD$/);
const consentUpdates=w.dataLayer.filter(command=>command[0]==='consent'&&command[1]==='update');
assert.equal(consentUpdates.at(-1)[2].analytics_storage,'granted','Measurement acceptance grants analytics only');
for(const permission of ['ad_storage','ad_user_data','ad_personalization']){
  assert.equal(consentUpdates.at(-1)[2][permission],'denied','Measurement acceptance must not grant '+permission);
}
assert.equal(w.document.querySelectorAll('script[src*="googlesyndication.com"],script[src*="fundingchoicesmessages.google.com"]').length,0,'Accepting measurement does not activate ads or a CMP');
click(w,'[data-accept]');assert.equal(tags(w),1,'Repeated accept does not duplicate tag');
assert.equal(w.localStorage.getItem('ih-theme-preference'),null,'Analytics permission does not imply theme storage');
w=page(valid());assert.equal(tags(w),0,'Saved refusal respected');
w.document.cookie='_ga=test;path=/;secure';
click(w,'[data-necessary]');assert(!w.document.cookie.includes('_ga='),'Analytics cookie cleared on refusal');
w=page(valid({analytics:true}));assert.equal(tags(w),1,'Saved unexpired opt-in respected');
// Withdrawal persists refusal; a fresh page models the deliberate reload.
click(w,'[data-necessary]');const withdrawn=JSON.parse(w.localStorage.getItem(KEY));
assert.equal(withdrawn.analytics,false);w=page(withdrawn);assert.equal(tags(w),0,'No tracker after withdrawal/reload');
w=page(valid({analytics:true,expires:Date.now()-1}));assert.equal(tags(w),0,'Expired consent does not load tracking');
w=page(valid({analytics:true,expires:Date.now()+181*86400000}));assert.equal(tags(w),0,'Invalid future consent rejected');
w=page(valid({external:true}));assert.match(w.document.querySelector('iframe').src,/maps\.google\.com/);
click(w,'[data-necessary]');assert.equal(w.document.querySelector('iframe').getAttribute('src'),null,'Map removed on withdrawal');
console.log('PASS: initial denial, saved refusal, explicit acceptance, no duplicate tag, optional theme, withdrawal/reload, expired/malformed consent, map gating and cookie removal');
