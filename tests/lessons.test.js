const {JSDOM}=require('jsdom'),fs=require('fs');
const dom=new JSDOM(fs.readFileSync((process.argv[2]||require('path').resolve(__dirname,'../dist/learn.html')),'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.matchMedia=()=>({matches:false});w.confirm=()=>true}});
const w=dom.window,ev=c=>w.eval(c),fails=[];let lessons=0,typed=0;
const press=ch=>{const k=ch===' '?['Space',false]:ev(`(k=>k&&[k.c,!!k.sh])(BYC[${JSON.stringify(ch)}])`);if(!k)return false;
 w.document.body.dispatchEvent(new w.KeyboardEvent('keydown',{key:ch===' '?' ':'¿',code:k[0],shiftKey:k[1],bubbles:true,cancelable:true}));typed++;return true};
for(const [L,lay] of [['fa','iran'],['en','qwerty'],['en','dvorak'],['en','colemak']]){
 ev(`S.lay['${L}']='${lay}';applyLay();S.lang='${L}';S.m='lesson';buildKb()`);const n=ev('LS().length');
 if(!ev("!!document.querySelector('[data-c=ShiftLeft]')"))fails.push('no shift key');
 if(ev("document.getElementById('layS')")===null&&false)fails.push('x');
 for(let lv=0;lv<n;lv++){ev(`S.stars={};for(let j=0;j<${n};j++)S.stars['${L}'+j]=1;S.lv=${lv};ui();begin()`);lessons++;
  if(!ev("!!document.getElementById('layS')"))fails.push('no selector');
  if(ev('isInfo()')){ev("document.querySelector('[data-act=info]').click()");if(ev(`S.stars['${L}${lv}']`)!==3)fails.push(`${L}/${lay} ${lv} info`);continue}
  const txt=ev('text');let ok=true;
  if(L==='en'&&lay==='dvorak'&&lv===3&&![...txt].every(c=>'uhid '.includes(c)))fails.push('dvorak lesson letters: '+txt.slice(0,30));
  for(const ch of txt)if(!press(ch)){ok=false;fails.push(`${L}/${lay} ${lv} untypable ${JSON.stringify(ch)}`);break}
  if(ok&&!ev("document.getElementById('md').classList.contains('show')"))fails.push(`${L}/${lay} ${lv} unfinished`);
  if(ok&&!(ev(`S.stars['${L}${lv}']`)>=1))fails.push(`${L}/${lay} ${lv} not passed`)}
 for(const s of ev(`[].concat(WORDS.${L},SENT.${L},${L==='fa'?'WSH.fa,SSH.fa':'[]'})`))for(const ch of s)if(ch!==' '&&!ev(`!!BYC[${JSON.stringify(ch)}]`))fails.push(`${L}/${lay} untypable ${ch} in ${s}`);
}
ev("S.lay.en='qwerty';applyLay();S.lang='fa';buildKb()");
console.log(JSON.stringify({lessons,typed,nfails:fails.length,fails:fails.slice(0,12)}));
process.exit(fails.length?1:0)
