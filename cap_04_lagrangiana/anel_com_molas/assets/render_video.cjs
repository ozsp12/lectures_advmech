const fs=require('fs'), vm=require('vm'),{createCanvas,GlobalFonts}=require('@napi-rs/canvas');
const font='/usr/share/fonts/truetype/dejavu/';
for(const f of ['DejaVuSans.ttf','DejaVuSans-Bold.ttf']) {
  if(fs.existsSync(font+f)) GlobalFonts.registerFromPath(font+f,'Lecture Sans');
}
const family=fs.existsSync(font+'DejaVuSans.ttf')?'Lecture Sans':'sans-serif';
const js=fs.readFileSync('video_engine.js','utf8');
const frames=JSON.parse(fs.readFileSync('video_states.json','utf8'));
const canvas=createCanvas(1280,720),ctx=canvas.getContext('2d');
const sandbox=vm.createContext({ctx,family});
vm.runInContext(js,sandbox);
vm.runInContext(`const originalLabel=label;
label=function(ctx,message,x,y,options={}) {
  originalLabel(ctx,message,x,y,{...options,size:Math.max(20,(options.size||12)*1.55),font:family});
};
let run = newRun(MODEL,MODEL.presets[0][1],0);
run.camera.yaw=-.28;run.camera.elevation=.17;
run.travel=.55;run.video=true;
`,sandbox);
const state=()=>vm.runInContext('run.state.slice()',sandbox);
function render(t,title,sub,freeze=false) {
  ctx.fillStyle='#0d1c2a';ctx.fillRect(0,0,1280,720);
  ctx.save();ctx.translate(0,65);
  vm.runInContext('gridBackground(ctx,1280,540);drawRing(ctx,1280,540,run,false);',sandbox);
  ctx.restore();
  const [x,theta,v]=state();
  // Fixed origin and displacement arrow on a separate, expanded, metric scale.
  // At X=0 the displacement is zero, not an artificial arrow.
  ctx.save();
  const origin=220, gy=110, scale=420, tip=origin+x*scale;
  ctx.font='bold 23px '+family;ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.fillStyle='#91d9ed';ctx.fillText('Displacement X',origin,79);
  ctx.strokeStyle='#526c83';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(55,gy);ctx.lineTo(385,gy);ctx.stroke();
  ctx.strokeStyle='#bdcdd8';ctx.beginPath();ctx.moveTo(origin,gy-12);ctx.lineTo(origin,gy+12);ctx.stroke();
  ctx.fillStyle='#bdd6e6';ctx.font='20px '+family;ctx.fillText('0',origin,gy+23);
  ctx.strokeStyle='#91d9ed';ctx.fillStyle='#91d9ed';ctx.lineWidth=4;
  if(Math.abs(tip-origin)>5){
    const sign=Math.sign(x);ctx.beginPath();ctx.moveTo(origin,gy);ctx.lineTo(tip,gy);ctx.stroke();
    ctx.beginPath();ctx.moveTo(tip,gy);ctx.lineTo(tip-sign*11,gy-7);ctx.lineTo(tip-sign*11,gy+7);ctx.closePath();ctx.fill();
  }else{ctx.beginPath();ctx.arc(tip,gy,5,0,2*Math.PI);ctx.fill();}
  ctx.restore();
  ctx.textBaseline='alphabetic';ctx.fillStyle='#e4f3ff';ctx.font='bold 32px '+family;ctx.textAlign='left';ctx.fillText(title,35,42);
  ctx.fillStyle='#142638';ctx.fillRect(0,605,1280,115);
  ctx.font='bold 25px '+family;ctx.fillStyle='#bdd6e6';ctx.fillText('t = '+t.toFixed(3)+' s',35,646);
  ctx.fillStyle='#91d9ed';ctx.fillText('X = '+x.toFixed(3)+' m',330,646);
  ctx.fillStyle='#ffc078';ctx.fillText('θ = '+(theta*180/Math.PI).toFixed(1)+'°',660,646);
  ctx.fillStyle='#91d9ed';ctx.fillText('dX/dt = '+(Math.abs(v)<.0005?'0.000':v.toFixed(3))+' m/s',920,646);
  ctx.font='26px '+family;ctx.fillStyle=freeze?'#ffc078':'#e4f3ff';
  ctx.fillText(sub,35,692);
  return canvas.toBuffer('image/jpeg',87);
}
function rawwrite(folder,i,buf){fs.writeFileSync(folder+'/frame-'+String(i).padStart(4,'0')+'.jpg',buf)}
const turn=frames.turn_time;
let tNow=0, frozen=false, count=0;
fs.mkdirSync('release_frames',{recursive:true});
function step(t){sandbox.s=Math.abs(t-turn)<1e-10?frames.turn:frames.release[Math.round(t*30)];vm.runInContext('run.state=s.slice()',sandbox);tNow=t}
for(let i=0;i<360;i++){
 const t=i/30;
 if(!frozen && t>turn){step(turn); const buf=render(turn,'Release from rest at 60°','First turning point: the ring stops and reverses.',true);for(let j=0;j<60;j++)rawwrite('release_frames',count++,buf);fs.writeFileSync('ring_turning_point.jpg',buf);frozen=true}
 step(t);const buf=render(t,'Release from rest at 60°',t<turn?'The ring initially moves right.':'Coupled nonlinear motion');
 if(i===0)fs.writeFileSync('ring_release_poster.jpg',buf);
 rawwrite('release_frames',count++,buf)
}
for(const [name,w,r,desc] of [['slow',2.468411402191303,1.4393289093819088,'In phase: X and aθ have the same sign.'],['fast',4.446605000078706,-2.09319684459541,'Out of phase: X and aθ have opposite signs.']]){
 const folder=name+'_frames';fs.mkdirSync(folder,{recursive:true});
 for(let i=0;i<240;i++){
  const t=i/30;
  sandbox.s=frames[name][i];vm.runInContext('run.state=s.slice()',sandbox);
  const buf=render(t,name==='slow'?'Slow normal mode: ω = 2.468 rad/s':'Fast normal mode: ω = 4.447 rad/s',desc+'  Linear approximation, A = 0.08 m.');
  if(i===0)fs.writeFileSync(name+'_mode_poster.jpg',buf);
  rawwrite(folder,i,buf)
 }
}
console.log('release: '+count+' frames, modes: 240 frames each');
