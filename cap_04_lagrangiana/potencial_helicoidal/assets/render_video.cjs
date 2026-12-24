const fs=require('fs'),vm=require('vm'),{createCanvas}=require('@napi-rs/canvas');
const js=fs.readFileSync('video_engine.js','utf8');
const frames=JSON.parse(fs.readFileSync('video_states.json','utf8'));
const canvas=createCanvas(1920,1080),ctx=canvas.getContext('2d');
const scene=createCanvas(960,835),sc=scene.getContext('2d');
const sandbox=vm.createContext({ctx:sc});
vm.runInContext(js,sandbox);
vm.runInContext(`let runs=[newRun(MODEL,MODEL.presets[0][1],0),newRun(MODEL,MODEL.presets[1][1],1)];
for(let r of runs){r.camera.yaw=-.38;r.camera.elevation=.43;}
drawCrossSection=function(ctx,width,height,position,R){
 const cx=width-160,cy=height-190,rad=102,scale=rad/Math.max(.95,Math.hypot(position[0],position[1])*1.10);
 disk(ctx,cx,cy,rad+20,"#122437");
 ctx.beginPath();ctx.arc(cx,cy,R*scale,0,TAU);ctx.strokeStyle=COLORS.blue;ctx.lineWidth=2.5;ctx.stroke();
 arrow(ctx,cx-rad,cy,cx+rad,cy,COLORS.secondary,1.6,9);
 arrow(ctx,cx,cy+rad,cx,cy-rad,COLORS.secondary,1.6,9);
 label(ctx,"x",cx+rad+5,cy-10,{size:24});label(ctx,"y",cx+10,cy-rad-12,{size:24});
 disk(ctx,cx+position[0]*scale,cy-position[1]*scale,8,COLORS.amber);
 label(ctx,"xy view",cx,cy+rad+34,{size:25,align:"center",color:COLORS.light});
};
const originalLabel=label; label=function(ctx,msg,x,y,options={}){originalLabel(ctx,msg,x,y,{...options,size:Math.max(26,(options.size||13)*2)});};
`,sandbox);
fs.mkdirSync('frames',{recursive:true});
function txt(msg,x,y,size=35,color='#e1eff6',weight='normal'){
ctx.textAlign='center';ctx.fillStyle=color;ctx.font=weight+' '+size+'px sans-serif';ctx.fillText(msg,x,y);
}
let n=0;
for(let i=0;i<360;i++){
  ctx.fillStyle='#0d1c2a';ctx.fillRect(0,0,1920,1080);
  for(let j=0;j<2;j++){
    sandbox.frame=frames[j][i];sandbox.trail=frames[j].slice(Math.max(0,i-150),i+1).map(row=>row.slice(0,3));sandbox.j=j;
    vm.runInContext('runs[j].state=frame.slice();runs[j].trail=trail;runs[j].tick=2*'+i,sandbox);
    const state=vm.runInContext(`gridBackground(ctx,960,835);drawHelix(ctx,960,835,runs[${j}],true);runs[${j}].state.slice()`,sandbox);
    ctx.drawImage(scene,960*j,85);
    txt(j===0?'Exact helix':'Perturbed orbit',960*j+480,55,46,'#e1eff6','bold');
    txt('ρ = '+Math.hypot(state[0],state[1]).toFixed(3)+' m      z = '+state[2].toFixed(3)+' m',960*j+480,974,42,'#ffc078','bold');
  }
  ctx.strokeStyle='#46637a';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(960,0);ctx.lineTo(960,1000);ctx.stroke();
  txt('t = '+(i/30).toFixed(2)+' s     |     Cyan: ψ = 0, ρ = R = 0.60 m',960,1045,36,'#b6d9e8');
  const buf=canvas.toBuffer('image/jpeg',90);
  fs.writeFileSync('frames/helix-'+String(n++).padStart(4,'0')+'.jpg',buf);
  if(i===0)fs.writeFileSync('helix_poster.jpg',buf);
  if(i===180){ fs.writeFileSync('helix_at_6s.jpg',buf); for(let k=0;k<60;k++)fs.writeFileSync('frames/helix-'+String(n++).padStart(4,'0')+'.jpg',buf); }
  // Physical states and trails are supplied by Python.
}
