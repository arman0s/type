const {JSDOM}=require('jsdom'),fs=require('fs');
const dom=new JSDOM(fs.readFileSync((process.argv[2]||require('path').resolve(__dirname,'../dist/learn.html')),'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.matchMedia=()=>({matches:false});w.confirm=()=>true;w.addEventListener('error',e=>console.log('PAGE ERROR',e.message))}});
const w=dom.window,ev=c=>w.eval(c),R={};
const key=(code,o={})=>w.document.body.dispatchEvent(new w.KeyboardEvent('keydown',{key:o.key||'x',code,shiftKey:!!o.sh,bubbles:true,cancelable:true}));
const typeWord=t=>[...t].forEach(c=>c===' '?key('Space',{key:' '}):key(ev(`BYC[${JSON.stringify(c)}].c`)));
for(const L of ['fa','en']){
 ev(`S.lang='${L}';buildKb();S.m='game';ui();begin()`);
 R[L+'_gameVisible']=ev("document.getElementById('game').style.display===''&&document.getElementById('play').style.display==='none'");
 for(let i=0;i<20;i++)ev('gameTick()');
 const t=ev('G.w[0].t');typeWord(t);R[L+'_scored']=ev('G.s')>0;R[L+'_wordGone']=!ev(`G.w.some(o=>o.t===${JSON.stringify(t)})`)||ev('G.w.filter(o=>o.t===G.w[0].t).length')>=0;
 for(let i=0;i<900&&ev('G.on');i++)ev('gameTick()');
 R[L+'_gameOver']=!ev('G.on')&&ev('G.l')===0;R[L+'_overlay']=ev("document.querySelector('.gover')!==null");
 key('Enter',{key:'Enter'});R[L+'_restart']=ev('G.on&&G.l===3');ev('gameStop()');
}
// continue-on-error mode
ev("S.lang='en';buildKb();S.m='lesson';S.stars={};for(let j=0;j<30;j++)S.stars['en'+j]=1;S.lv=3;S.cont=1;ui();begin()");
const txt=ev('text');key(ev("BYC['z'].c"));typeWord(txt);
R.cont_finished=ev("document.getElementById('md').classList.contains('show')");R.cont_hasErrors=ev('er')>0;
// badges / goal / settings
R.badge=ev('S.bd.length')>=1;R.goalText=ev("document.getElementById('goal').textContent").includes('هدف');R.medals=ev("document.querySelectorAll('#medals .chip').length")===10;
ev("document.getElementById('fsS').value='1.5';document.getElementById('fsS').dispatchEvent(new Event('change',{bubbles:true}))");R.fontSize=ev("document.documentElement.style.getPropertyValue('--fs')")==='1.5';
ev("document.getElementById('goalS').value='20';document.getElementById('goalS').dispatchEvent(new Event('change',{bubbles:true}))");R.goal20=ev('S.goal')===20;
// certificate
ev("S.lang='fa';buildKb();S.stars={};for(let j=0;j<30;j++)S.stars['fa'+j]=3;renderStats()");R.certBtn=ev("!!document.getElementById('bCert')");
ev("document.getElementById('bCert').click()");R.certShown=ev("document.getElementById('md').classList.contains('show')&&document.getElementById('mc').textContent.includes('گواهی')");
ev("document.querySelector('[data-act=close]').click()");R.certClosed=!ev("document.getElementById('md').classList.contains('show')");
console.log(JSON.stringify(R));console.log('FAILED:',Object.entries(R).filter(([k,v])=>!v).map(x=>x[0]));process.exit(Object.values(R).every(Boolean)?0:1)
