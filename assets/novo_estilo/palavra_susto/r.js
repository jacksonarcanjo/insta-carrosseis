const{chromium}=require('playwright');const n=process.argv[2];(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForSelector('body[data-ready]');let i=0;
for(const s of await p.$$('section'))await s.screenshot({path:__dirname+'/out/'+n+'_'+(++i)+'.png'});await b.close()})()
