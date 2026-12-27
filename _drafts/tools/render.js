const {chromium}=require('playwright');const fs=require('fs');
const pages=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const vp of [{width:390,height:844},{width:1440,height:900}]){
 const ctx=await b.newContext({viewport:vp});
 // Google Tag Manager is not reachable from the build container: answer it with an empty script, so only the site's own errors are reported
 await ctx.route('https://www.googletagmanager.com/**',r=>r.fulfill({contentType:'text/javascript',body:''}));
 for(const p of pages){const pg=await ctx.newPage();const errs=[];
  pg.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text().slice(0,120))});
  pg.on('pageerror',e=>errs.push('pageerror:'+e.message.slice(0,120)));
  pg.on('requestfailed',r=>{const u=r.url();if(u.includes('localhost'))errs.push('reqfail:'+u)});
  pg.on('response',r=>{if(r.status()>=400&&r.url().includes('localhost'))errs.push(r.status()+':'+r.url())});
  try{await pg.goto('http://localhost:8765'+p,{waitUntil:'load',timeout:15000});}catch(e){errs.push('nav:'+e.message.slice(0,80))}
  const r=await pg.evaluate(()=>{const de=document.documentElement;const over=de.scrollWidth-de.clientWidth;
   const wide=[];if(over>0){for(const el of document.querySelectorAll('body *')){const rc=el.getBoundingClientRect();if(rc.right>de.clientWidth+1||rc.left<-1){wide.push(el.tagName+'.'+(el.className||'').toString().slice(0,30)+' '+Math.round(rc.left)+'..'+Math.round(rc.right));if(wide.length>4)break;}}}
   const brokenImg=[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src);
   const small=[...document.querySelectorAll('a,button')].filter(a=>{const rc=a.getBoundingClientRect();return rc.width>0&&rc.height>0&&rc.height<24&&getComputedStyle(a).display!=='inline'}).length;
   return {over,wide,brokenImg,small,h:de.scrollHeight}});
  if(r.over>0||r.brokenImg.length||errs.length) console.log(vp.width,p,JSON.stringify({over:r.over,wide:r.wide,broken:r.brokenImg,errs}));
  await pg.close();}
 await ctx.close();}
await b.close();})();
