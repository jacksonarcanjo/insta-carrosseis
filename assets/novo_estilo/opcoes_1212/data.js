const SL=[
 {img:'b1.jpg',pos:'50% 60%',lab:'pra quem segura todo mundo',t6:['O forte','também <i>cansa</i>'],t7:['O forte','também cansa'],row:['aquele','que','aguenta','tudo'],it:'esse post é <i>pra ele.</i>'},
 {img:'b6.jpg',pos:'80% 50%',lab:'repara no seu grupo',t6:['Todo grupo','tem <i>um</i>'],t7:['Todo grupo','tem um'],row:['resolve','escuta','faz','piada'],it:'e ninguém pergunta <i>como ele tá.</i>'},
 {img:'b3.jpg',pos:'50% 0%',lab:'por fora',t6:['O peso','não <i>aparece</i>'],t7:['O peso','não aparece'],row:['sorri','segue','aguenta'],it:'por dentro carrega <i>o dos outros e o dele.</i>'},
 {img:'b4.jpg',pos:'50% 60%',lab:'um dia',t6:['Até que','<i>quebra</i>'],t7:['Até que','quebra'],row:['força','sem','descanso','vira','esgotamento'],it:'e ele não avisa <i>antes de chegar.</i>'},
 {img:'b5.jpg',pos:'50% 72%',lab:'se você é o forte',t6:['Pede ajuda','<i>também</i>'],t7:['Pede ajuda','também'],row:['ser','forte','não','é','aguentar','sozinho'],it:'e sendo honesto: nem todo mundo vai saber te segurar. <i>procura quem sabe, ou um profissional.</i>'},
 {img:'b7.jpg',pos:'50% 4%',lab:'lembra disso',t6:['Você não precisa','ser o <i>mais forte</i>'],t7:['Você não precisa','ser o mais forte'],row:['só','precisa','não','carregar','sozinho'],it:'salva pra mandar <i>pro forte do seu grupo.</i>',last:true},
];
function fit(){document.querySelectorAll('[data-w]').forEach(e=>{e.style.fontSize='100px';e.style.display='inline-block';const w=e.getBoundingClientRect().width;e.style.fontSize=Math.min(100*(+e.dataset.w)/w,+(e.dataset.max||400))+'px';e.style.display='block';});}
function ready(){fit();Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=i.onerror=r))).then(()=>document.body.dataset.ready=1);}
