// máscara do texto (branco no preto), 2x
const{chromium}=require('playwright');const F='file:///tmp/claude-0/s/348437301764/scratchpad/fonts/';
const T={1:[['natal é',540,215,255],['barulho',540,420,315]],
2:[['é todo mundo',540,222,240],['falando junto',540,412,240]],
3:[['e aquele',700,215,205],['lugar vazio',690,395,205]],
4:[['e sendo honesto,',540,205,190],['tem ano',540,370,270],['que pesa',540,555,270]],
5:[['aí alguém puxa',540,230,212],['uma cadeira',540,430,250]],
6:[['sempre cabe',540,210,235],['mais um',540,400,270]]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
for(const f of ['sacramento'])for(const k in T){await p.setContent(`<style>@font-face{font-family:X;src:url(${F}${f}/package/files/${f}-latin-400-normal.woff2)}body{margin:0;background:#000}div{position:absolute;white-space:nowrap;font-family:X;color:#fff;line-height:1;transform:translate(-50%,-50%)}</style>`);
await p.goto('file://'+__dirname+'/v.html');await p.setContent(`<style>@font-face{font-family:X;src:url(${F}${f}/package/files/${f}-latin-400-normal.woff2)}body{margin:0;background:#000}div{position:absolute;white-space:nowrap;font-family:X;color:#fff;line-height:1;transform:translate(-50%,-50%)}</style>`+T[k].map(([t,x,y,s])=>`<div style="left:${x}px;top:${y}px;font-size:${f=='pacifico'?s*.72:s}px">${t}</div>`).join(''));
await p.evaluate(()=>document.fonts.load('40px X').then(()=>document.fonts.ready));const N=T[k].length;for(let q=0;q<N;q++){await p.evaluate(q=>document.querySelectorAll('div').forEach((e,i)=>e.style.visibility=i==q?'visible':'hidden'),q);await p.screenshot({path:`${__dirname}/m/l_${k}_${q}.png`})}}
await p.setContent(`<style>@font-face{font-family:Y;font-weight:700;src:url(${F}figtree/package/files/figtree-latin-700-normal.woff2)}body{margin:0;background:#000}div{position:absolute;left:0;width:1080px;text-align:center;top:1276px;font:700 42px/1 Y;letter-spacing:-.02em;color:#fff}</style><div>feliz natal. siga @darkgoodvibes</div>`);await p.evaluate(()=>document.fonts.load('700 40px Y').then(()=>document.fonts.ready));await p.screenshot({path:__dirname+'/m/siga.png'});await b.close()})()
