# Horror Lie - everything in one file: server + page + jumpscare picture.
# Start command on Render:  python "app(horror-lie).py"
import os
import base64
from flask import Flask, Response, jsonify

app = Flask(__name__)

JUMPSCARE = base64.b64decode("""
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
""")

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Horror Lie</title>
<style>
:root{--bg:hsl(200,45%,93%);--fg:hsl(210,30%,25%)}
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:var(--bg);color:var(--fg);font-family:Georgia,serif;overflow:hidden;transition:background .9s,color .9s}
#cam{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;pointer-events:none;transform:scaleX(-1)}
#scan{position:fixed;inset:0;pointer-events:none;opacity:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.4) 0 1px,transparent 1px 3px)}
#vig{position:fixed;inset:0;pointer-events:none;opacity:0;background:radial-gradient(circle,transparent 30%,#000 100%)}
main{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:24px;text-align:center;gap:28px}
#q{font-size:clamp(22px,6vw,34px);min-height:4em;max-width:620px;line-height:1.4;white-space:pre-wrap}
small{display:block;max-width:460px;line-height:1.5;font-size:16px;opacity:.85}
.row{display:flex;gap:18px}
button{font:inherit;font-size:22px;padding:14px 36px;border:2px solid currentColor;background:transparent;color:inherit;border-radius:10px;cursor:pointer}
button:active{transform:scale(.96)}
#err{color:#c33;min-height:1.2em}
#scare{position:fixed;inset:0;display:none;background:#000;z-index:9}
#dead{position:fixed;inset:0;display:none;z-index:10;flex-direction:column;align-items:center;justify-content:center;gap:20px;color:#c00;font-size:42px}
.glitch{animation:gl .15s steps(2) 1}
@keyframes gl{0%{transform:translate(-8px,2px) skewX(9deg);text-shadow:5px 0 #f0f,-5px 0 #0ff;clip-path:inset(8% 0 55% 0)}50%{transform:translate(9px,-3px);text-shadow:-4px 0 #f00;clip-path:inset(50% 0 8% 0)}100%{transform:none;clip-path:none}}
@media (prefers-reduced-motion:reduce){.glitch{animation:none}}
</style></head><body>
<video id="cam" playsinline muted></video><div id="scan"></div><div id="vig"></div>

<main id="intro">
  <div style="font-size:clamp(28px,8vw,44px)">Horror Lie</div>
  <small>This game uses your camera. A small AI runs on your own phone to look at the room. Nothing is sent anywhere and nothing is saved. Don't show anything private.<br><br>Answer only <b>yes</b> or <b>no</b>. Lie twice on the same question and you lose.<br><br>Contains loud sound, flashing lights and a jumpscare. Check your volume. Not for people sensitive to flashing lights.</small>
  <button id="go">Allow camera and begin</button><div id="err"></div>
</main>

<main id="box" style="display:none">
  <div id="q"></div>
  <div class="row" id="btns" style="visibility:hidden"><button id="yes">Yes</button><button id="no">No</button></div>
</main>

<canvas id="scare"></canvas>
<div id="dead"><div id="dt">YOU LIED.</div><button id="again" style="color:#c00">Play again</button></div>

<script src="https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.22.0"></script>
<script src="https://cdn.jsdelivr.net/npm/@tensorflow-models/coco-ssd@2.2.3"></script>
<script>
const $=id=>document.getElementById(id), TOTAL=12;
const scareImg=new Image();scareImg.src='jumpscare.jpg';
let n=0,I=0,qid=null,question="",busy=false,over=false,stream,AC,humG,lastQs=[],gameToken=(crypto.randomUUID?crypto.randomUUID():String(Date.now())+Math.random());

function look(){
  I=Math.min(1,n/(TOTAL-1));
  const r=document.documentElement.style;
  r.setProperty('--bg',`hsl(${200-200*I},${45+25*I}%,${93-90*I}%)`);
  r.setProperty('--fg',`hsl(${210-210*I},${30+20*I}%,${25+62*I}%)`);
  $('scan').style.opacity=I*.6; $('vig').style.opacity=I;
  const c=$('cam'); c.style.opacity=I*.3; c.style.filter=`grayscale(${I}) contrast(${1+I}) hue-rotate(${I*50}deg)`;
  if(humG) humG.gain.setTargetAtTime(.02+.14*I,AC.currentTime,.5);
}
setInterval(()=>{
  if(over||!I) return;
  if(Math.random()<I*I*.9){const b=$('box');b.classList.add('glitch');setTimeout(()=>b.classList.remove('glitch'),160)}
  if(I>.5&&Math.random()<.12){document.body.style.filter='invert(1)';setTimeout(()=>document.body.style.filter='',60)}
},400);

function audio(){
  AC=new (window.AudioContext||window.webkitAudioContext)();
  const o=AC.createOscillator();o.frequency.value=50;humG=AC.createGain();humG.gain.value=.02;o.connect(humG);humG.connect(AC.destination);o.start();
  (function beat(){
    if(over) return;
    if(I>.3){thump();setTimeout(thump,170)}
    setTimeout(beat,1200-700*I);
  })();
}
function thump(){
  const d=AC.currentTime,o=AC.createOscillator(),g=AC.createGain();
  o.frequency.setValueAtTime(70,d);o.frequency.exponentialRampToValueAtTime(35,d+.15);
  g.gain.setValueAtTime(.5*I,d);g.gain.exponentialRampToValueAtTime(.001,d+.2);
  o.connect(g);g.connect(AC.destination);o.start(d);o.stop(d+.25);
}
function scream(){
  const d=AC.currentTime,g=AC.createGain(),ws=AC.createWaveShaper();
  ws.curve=new Float32Array(256).map((_,i)=>Math.tanh((i-128)/10));
  g.connect(ws);ws.connect(AC.destination);
  g.gain.setValueAtTime(1,d);
  for(let i=1;i<50;i++)g.gain.setValueAtTime(i%3?1:.12,d+i*.07);
  g.gain.setValueAtTime(.8,d+3.5);g.gain.exponentialRampToValueAtTime(.001,d+3.9);
  [-1,0,1,2].forEach(k=>{
    const o=AC.createOscillator();o.type='sawtooth';o.detune.value=k*55;
    o.frequency.setValueAtTime(200,d);o.frequency.exponentialRampToValueAtTime(2100,d+.15);
    for(let i=1;i<16;i++)o.frequency.setValueAtTime(900+Math.random()*1300,d+.15+i*.22);
    o.frequency.exponentialRampToValueAtTime(500,d+3.8);
    o.connect(g);o.start(d);o.stop(d+3.9);
  });
  const bo=AC.createOscillator(),bg=AC.createGain();
  bo.frequency.setValueAtTime(60,d);bo.frequency.exponentialRampToValueAtTime(22,d+.8);
  bg.gain.setValueAtTime(2.5,d);bg.gain.exponentialRampToValueAtTime(.001,d+1);
  bo.connect(bg);bg.connect(AC.destination);bo.start(d);bo.stop(d+1);
  const b=AC.createBuffer(1,AC.sampleRate*3.9,AC.sampleRate),a=b.getChannelData(0);
  for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1;
  const s=AC.createBufferSource();s.buffer=b;s.connect(g);s.start(d);
}

function capture(){
  const v=$('cam'),c=document.createElement('canvas');
  c.width=480;c.height=Math.round(480*(v.videoHeight||360)/(v.videoWidth||480));
  c.getContext('2d').drawImage(v,0,0,c.width,c.height);
  return c.toDataURL('image/jpeg',.6);
}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function type(t){
  const q=$('q');q.textContent='';
  for(const ch of t){q.textContent+=ch;await sleep(30+60*I+(Math.random()<I*.1?250:0))}
}
function post(u,b){return fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)})}

let model,cur=null,tries=0,used=[];
const cam=$('cam'),mc=document.createElement('canvas');mc.width=32;mc.height=24;
const mx=mc.getContext('2d',{willReadFrequently:true});
let prev=null,cen=[],edg=[],lum=128;
const avg=a=>a.length?a.reduce((t,v)=>t+v,0)/a.length:0;
function sample(){
  if(!cam.videoWidth)return;
  mx.drawImage(cam,0,0,32,24);const d=mx.getImageData(0,0,32,24).data;
  const g=new Uint8Array(768);let sum=0,cc=0,ec=0,cn=0,en=0;
  for(let i=0;i<768;i++){
    const v=d[i*4]*.3+d[i*4+1]*.59+d[i*4+2]*.11;g[i]=v;sum+=v;
    if(prev){const x=i%32,ch=Math.abs(v-prev[i])>28?1:0;if(x>=8&&x<24){cn++;cc+=ch}else{en++;ec+=ch}}
  }
  lum=sum/768;
  if(prev){cen.push(cc/cn);edg.push(ec/en);if(cen.length>10){cen.shift();edg.shift()}}
  prev=g;
}
async function dets(min){return model.detect(cam,30,min)}
async function scan(){
  const o={},pc=[];
  for(let i=0;i<2;i++){
    const d=await dets(.15);
    pc.push(d.filter(x=>x.class==='person'&&x.score>.5).length);
    d.forEach(x=>o[x.class]=Math.max(o[x.class]||0,x.score));
    await sleep(120);
  }
  o.people=Math.max(...pc);return o;
}
async function people(){
  const a=(await dets(.3)).filter(x=>x.class==='person'&&x.score>.5).length;
  const b=(await dets(.3)).filter(x=>x.class==='person'&&x.score>.5).length;
  return Math.min(a,b);
}
async function seen(k){const d=(await dets(.15)).filter(x=>x.class===k);return Math.max(0,...d.map(x=>x.score))>=.35?true:null}
const NAME={tv:'TV',couch:'sofa','dining table':'table','cell phone':'phone','potted plant':'plant','teddy bear':'teddy bear',refrigerator:'fridge'};
function pick(sc){
  const s=Math.min(4,n/3|0),L=lum,C=[];
  const add=(key,text,judge)=>{if(!used.slice(-4).includes(key))C.push({key,text,judge})};
  const P=Object.keys(sc).filter(k=>k!=='people'&&k!=='person'&&sc[k]>=.6&&!used.includes('o'+k));
  if(P.length&&s<3){
    const k=P[Math.random()*P.length|0],lb=NAME[k]||k;
    add('o'+k,`Is there ${/^[aeiou]/i.test(lb)?'an':'a'} ${lb} in the room?`,()=>seen(k));
  }
  if(s<=1&&(L>110||L<70))add('bright','Is the room bright?',async()=>lum>110?true:lum<70?false:null);
  if(s>=1&&(L>110||L<70))add('dark','Is it dark where you are?',async()=>lum<70?true:lum>110?false:null);
  if(s<=1)add('see','Can I see you right now?',async()=>{const p=await people();return p>=1?true:(lum>70?false:null)});
  const still=async()=>{const m=avg(cen);return m<.02?true:m>.08?false:null};
  if(s>=1&&s<=3)add('still',s==1?'You have not moved in a while. Are you sitting still?':'You have been completely still. Is that true?',still);
  if(s>=2)add('alone',['','','Are you alone in the room?','Are you sure you are alone?',"Don't turn around. Are you alone?"][s],async()=>{const p=await people();return p<=1?true:false});
  if(s>=2)add('edge',['','','Did something move behind you just now?','Something moved in the dark. Did you see it?','It moved again. Did you see it?'][s],async()=>{const m=avg(edg);return m>.05?true:m<.012?false:null});
  if(s>=3)add('behind',s==3?'Is someone standing behind you?':'Is someone standing right behind you?',async()=>{const p=await people();return p>=2?true:(p==1?false:(lum>70?false:null))});
  if(!C.length)add('see2','Can I see you right now?',async()=>{const p=await people();return p>=1?true:null});
  const c=C[Math.random()*C.length|0];used.push(c.key);return c;
}
async function ask(){
  busy=true;$('btns').style.visibility='hidden';$('q').textContent='...';
  try{cur=pick(await scan());tries=0;await type(cur.text)}
  catch(e){console.error(e);$('q').textContent='The room is too dark to see...';await sleep(2500);return ask()}
  $('btns').style.visibility='visible';busy=false;
}
async function answer(a){
  if(busy||over)return;busy=true;$('btns').style.visibility='hidden';
  let t=null;try{t=await cur.judge()}catch(e){console.error(e)}
  if(t===null||(a==='yes')===t){
    n++;look();if(n>=TOTAL)return win();await ask();
  }else if(++tries>=2){jumpscare()}
  else{
    $('box').classList.add('glitch');
    await type('Are you sure?\n\n'+cur.text);
    $('btns').style.visibility='visible';busy=false;
  }
}
async function win(){
  over=true;$('btns').style.visibility='hidden';
  await type('You told the truth. Every time.');await sleep(2500);
  await type('I was watching anyway.');stopCam();
}
$('yes').onclick=()=>answer('yes');$('no').onclick=()=>answer('no');

function stopCam(){stream&&stream.getTracks().forEach(t=>t.stop())}


function jumpscare(){
  over=true;
  const snap=new Image();snap.src=capture();
  $('box').style.display='none';
  const c=$('scare');c.style.display='block';
  const W=c.width=innerWidth,H=c.height=innerHeight,x=c.getContext('2d');
  const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const words=['BEHIND YOU','I SAW YOU LIE','LOOK AT ME','YOU CANNOT LEAVE','SEE ME'];
  const t0=performance.now();let boom=false;
  (function draw(){
    const t=(performance.now()-t0)/1000;
    if(t>4.6){c.style.display='none';$('dead').style.display='flex';document.body.style.background='#000';stopCam();return}
    x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;
    x.fillStyle='#000';x.fillRect(0,0,W,H);
    if(t<.7){
      if(snap.complete&&Math.random()<.25){x.globalAlpha=.1;x.drawImage(snap,0,0,W,H);x.globalAlpha=1}
      requestAnimationFrame(draw);return;
    }
    if(!boom){boom=true;scream();navigator.vibrate&&navigator.vibrate([200,60,200,60,200,60,800])}
    const u=t-.7,k=Math.min(1,u*8),r=Math.random();
    if(!(scareImg.complete&&scareImg.naturalWidth)){const r2=Math.min(W,H)*(.25+.15*k);x.fillStyle='#cfc9b8';x.beginPath();x.ellipse(W/2,H/2,r2*.8,r2*1.1,0,0,7);x.fill();x.fillStyle='#000';[-1,1].forEach(s=>{x.beginPath();x.ellipse(W/2+s*r2*.3,H/2-r2*.3,r2*.2,r2*.28,0,0,7);x.fill()});x.beginPath();x.ellipse(W/2,H/2+r2*.55,r2*.45,r2*(.15+.3*k),0,0,7);x.fill()}else{
      const iw=scareImg.naturalWidth,ih=scareImg.naturalHeight;
      const z=(1+.6*k+u*.25)*(r<.2?1.4+Math.random():1);
      const sc=Math.max(W/iw,H/ih)*z,sh=30*k;
      x.save();x.translate(W/2,H/2);x.rotate((Math.random()-.5)*.08*k);
      x.drawImage(scareImg,-iw*sc*.53+(Math.random()-.5)*sh,-ih*sc*.55+(Math.random()-.5)*sh,iw*sc,ih*sc);
      x.restore();
    }
    x.globalCompositeOperation='multiply';
    x.fillStyle=`rgb(255,${40+Math.random()*60|0},${40+Math.random()*40|0})`;x.fillRect(0,0,W,H);
    x.globalCompositeOperation='source-over';
    if(!calm&&r>.88&&snap.complete){x.globalAlpha=.7;x.drawImage(snap,0,0,W,H);x.globalAlpha=1}
    for(let i=0;i<140;i++){x.fillStyle=`rgba(${Math.random()*255|0},${Math.random()*255|0},${Math.random()*255|0},.25)`;x.fillRect(Math.random()*W,Math.random()*H,Math.random()*60,2)}
    for(let i=0;i<14;i++){const y=Math.random()*H,h=8+Math.random()*80;x.drawImage(c,0,y,W,h,(Math.random()-.5)*160,y,W,h)}
    if(r<.3){x.fillStyle='#b00';x.font=`bold ${Math.min(W,H)*.12|0}px Georgia`;x.textAlign='center';x.fillText(words[Math.random()*words.length|0],W/2+(Math.random()-.5)*60,H*(.2+Math.random()*.6))}
    const g=x.createRadialGradient(W/2,H/2,Math.min(W,H)*.1,W/2,H/2,Math.max(W,H)*.7);
    g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.95)');x.fillStyle=g;x.fillRect(0,0,W,H);
    if(!calm){
      if(r<.08){x.globalCompositeOperation='difference';x.fillStyle='#fff';x.fillRect(0,0,W,H)}
      else if(r<.16){x.fillStyle='#000';x.fillRect(0,0,W,H)}
      else if(r<.2){x.fillStyle='rgba(255,0,0,.55)';x.fillRect(0,0,W,H)}
    }
    requestAnimationFrame(draw);
  })();
}
$('again').onclick=()=>location.reload();

$('go').onclick=async()=>{
  if(typeof cocoSsd==='undefined'){$('err').textContent='Could not load the AI. Check your internet and reload.';return}
  try{stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user'}});}
  catch(e){$('err').textContent='Camera blocked. Allow camera access in your browser to play.';return}
  $('go').disabled=true;$('go').textContent='Waking it up...';
  try{model=await cocoSsd.load({base:'lite_mobilenet_v2'})}
  catch(e){$('err').textContent='The AI failed to load. Reload and try again.';$('go').disabled=false;$('go').textContent='Allow camera and begin';return}
  cam.srcObject=stream;await cam.play();
  setInterval(sample,200);
  audio();$('intro').style.display='none';$('box').style.display='flex';look();
  setTimeout(ask,1200);
};
</script></body></html>
"""


@app.get("/")
def home():
    return Response(PAGE, mimetype="text/html")


@app.get("/jumpscare.jpg")
def jumpscare_image():
    return Response(JUMPSCARE, mimetype="image/jpeg")


@app.get("/health")
def health():
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
