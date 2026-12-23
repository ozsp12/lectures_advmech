
"use strict";
const G = 9.81;
const TAU = 2 * Math.PI;
const RECORD_INTERVAL = 1 / 60;
const MAX_TRIAL_STEP = 1 / 240;
const HISTORY_SECONDS = 12;
const TRAIL_SECONDS = 5;
const CAMERA = { yaw: -.32, elevation: .22 };
const COLORS = {
  background: "#0d1a29",
  grid: "#1b2c3f",
  axis: "#577188",
  light: "#d4e3ef",
  secondary: "#9bb0c4",
  blue: "#91d9ed",
  amber: "#ffc078",
  plotBlue: "#1d7798",
  plotAmber: "#a85d26"
};

function ringDerivative([X, theta, velocity, omega], p) {
  const sine = Math.sin(theta);
  const cosine = Math.cos(theta);
  const inertia = p.M + p.m * sine * sine;
  const horizontalForce = -2 * p.k * X + p.m * sine * (p.a * omega * omega + G * cosine);
  const acceleration = horizontalForce / inertia;
  const angularAcceleration = -(G * sine + cosine * acceleration) / p.a;
  return [velocity, omega, acceleration, angularAcceleration];
}

function ringEnergy([X, theta, velocity, omega], p) {
  const relativeSpeed = p.a * omega;
  const particleVx = velocity + Math.cos(theta) * relativeSpeed;
  const particleVy = Math.sin(theta) * relativeSpeed;
  const kinetic = (p.M * velocity ** 2 + p.m * (particleVx ** 2 + particleVy ** 2)) / 2;
  return kinetic + p.k * X * X - p.m * G * p.a * Math.cos(theta);
}

function rk4(derivative, state, step, parameters) {
  const k1 = derivative(state, parameters);
  const k2 = derivative(state.map((value, i) => value + step * k1[i] / 2), parameters);
  const k3 = derivative(state.map((value, i) => value + step * k2[i] / 2), parameters);
  const k4 = derivative(state.map((value, i) => value + step * k3[i]), parameters);
  return state.map((value, i) => value + step * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6);
}

function advanceState(model, state, parameters, duration) {
  let remaining = duration;
  let trialStep = MAX_TRIAL_STEP;
  let attempts = 0;

  while (remaining > 1e-14) {
    if (++attempts > 480) {
      throw new Error("The integrator reached its subdivision limit for these conditions.");
    }
    const h = Math.min(remaining, trialStep, MAX_TRIAL_STEP, model.stepLimit(state, parameters));
    const fullStep = rk4(model.derivative, state, h, parameters);
    const midpoint = rk4(model.derivative, state, h / 2, parameters);
    const halfSteps = rk4(model.derivative, midpoint, h / 2, parameters);

    // The difference between one full and two half steps estimates the fifth-order local error.
    let error = 0;
    for (let i = 0; i < state.length; i++) {
      const tolerance = 1e-11 + 1e-10 * Math.max(Math.abs(state[i]), Math.abs(halfSteps[i]));
      error = Math.max(error, Math.abs(halfSteps[i] - fullStep[i]) / (15 * tolerance));
    }
    if (!Number.isFinite(error)) {
      throw new Error("The numerical state exceeded available precision.");
    }
    if (error <= 1) {
      state = halfSteps;
      remaining -= h;
    }
    trialStep = h * Math.max(.2, Math.min(2, .9 / error ** .2));
  }
  return state;
}

const ringBase = { M: 2.4, m: .9, a: .95, k: 14, X0: 0, theta0: 60, V0: 0, omega0: 0 };
const MODEL = {
    derivative: ringDerivative,
    energy: ringEnergy,
    stepLimit: () => Infinity,
    initial: p => [p.X0, p.theta0 * Math.PI / 180, p.V0, p.omega0],
    position: ([X, theta], p) => [X + p.a * Math.sin(theta), -p.a * Math.cos(theta), 0],
    series: ([X, theta]) => [X, theta * 180 / Math.PI],
    seriesLabels: ["X (m)", "θ (°)"],
    minimumPlotSpan: [.1, 5],
    controls: [
      [
        ["M", "M", "kg", "Ring mass", .05, 20],
        ["m", "m", "kg", "Bead mass", .05, 20],
        ["a", "a", "m", "Ring radius", .1, 4],
        ["k", "k", "N/m", "Stiffness of each spring", .2, 150]
      ],
      [
        ["X0", "X₀", "m", "Initial ring displacement", -3, 3],
        ["theta0", "θ₀", "°", "Initial bead angle", -720, 720],
        ["V0", "Ẋ₀", "m/s", "Initial ring velocity", -10, 10],
        ["omega0", "θ̇₀", "rad/s", "Initial angular velocity", -25, 25]
      ]
    ],
    presets: [
      ["Bead displaced (60°)", ringBase],
      ["Ring displaced (0.45 m)", { ...ringBase, X0: .45, theta0: 0 }],
      ["Small oscillations (6°)", { ...ringBase, theta0: 6 }],
      ["Rotating bead", { ...ringBase, M: 6, m: .35, X0: .11, theta0: 0, omega0: 9 }]
    ],
    structureLabel: "Ring of mass M",
    sceneAria: "Three-dimensional view of a bead on a spring-mounted ring. Drag or use the arrow keys to orbit.",
    note: "Gravity: g = 9.81 m/s². Drag the scene or use the arrow keys to rotate the camera.",
    metrics: [["Time t", "s"], ["Displacement X", "m"], ["Angle θ", "°"], ["|ΔE|", "J"]]
};

function newRun(model, parameters, presetIndex, camera = { ...CAMERA }) {
  const state = model.initial(parameters);
  const energy = model.energy(state, parameters);
  const travel = Math.sqrt(Math.max(0, (energy + parameters.m * G * parameters.a) / parameters.k));
  return {
    model, parameters, presetIndex, state, energy, travel, camera,
    draft: null,
    tick: 0,
    trail: [model.position(state, parameters)],
    history: [[0, ...model.series(state)]]
  };
}

function tickRun(run) {
  run.state = advanceState(run.model, run.state, run.parameters, RECORD_INTERVAL);
  run.tick++;
  if (run.tick % 2 === 0) {
    run.trail.push(run.model.position(run.state, run.parameters));
    if (run.trail.length > TRAIL_SECONDS * 30 + 1) run.trail.shift();
  }
  if (run.tick % 4 === 0) {
    run.history.push([run.tick * RECORD_INTERVAL, ...run.model.series(run.state)]);
    if (run.history.length > HISTORY_SECONDS * 15 + 2) run.history.shift();
  }
}

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function number(value, digits) {
  return (Math.abs(value) < .5 * 10 ** -digits ? 0 : value).toFixed(digits).replace("-", "−");
}

function deviation(value) {
  return value === 0 ? "0" : value.toExponential(1).replace("e-", "e−");
}

function displayFrame(canvas, context) {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  const density = Math.min(window.devicePixelRatio || 1, 3);
  const deviceWidth = Math.round(width * density);
  const deviceHeight = Math.round(height * density);
  if (canvas.width !== deviceWidth || canvas.height !== deviceHeight) {
    canvas.width = deviceWidth;
    canvas.height = deviceHeight;
  }
  context.setTransform(density, 0, 0, density, 0, 0);
  context.lineCap = "round";
  context.lineJoin = "round";
  return { width, height };
}

function line(ctx, x1, y1, x2, y2, color, thickness = 1) {
  ctx.strokeStyle = color;
  ctx.lineWidth = thickness;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}

function label(ctx, message, x, y, options = {}) {
  const { color = COLORS.light, size = 13, align = "left", font = "system-ui", weight = 500 } = options;
  ctx.font = weight + " " + size + "px " + font;
  ctx.fillStyle = color;
  ctx.textAlign = align;
  ctx.textBaseline = "middle";
  ctx.fillText(message, x, y);
}

function disk(ctx, x, y, radius, color) {
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, TAU);
  ctx.fillStyle = color;
  ctx.fill();
}

function arrow(ctx, x1, y1, x2, y2, color, thickness = 1.3, head = 6) {
  const direction = Math.atan2(y2 - y1, x2 - x1);
  line(ctx, x1, y1, x2, y2, color, thickness);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(x2, y2);
  ctx.lineTo(x2 - head * Math.cos(direction - .45), y2 - head * Math.sin(direction - .45));
  ctx.lineTo(x2 - head * Math.cos(direction + .45), y2 - head * Math.sin(direction + .45));
  ctx.closePath();
  ctx.fill();
}

function gridBackground(ctx, width, height) {
  ctx.fillStyle = COLORS.background;
  ctx.fillRect(0, 0, width, height);
  ctx.beginPath();
  for (let x = (width / 2) % 24; x < width; x += 24) {
    ctx.moveTo(x, 0);
    ctx.lineTo(x, height);
  }
  for (let y = (height / 2) % 24; y < height; y += 24) {
    ctx.moveTo(0, y);
    ctx.lineTo(width, y);
  }
  ctx.strokeStyle = COLORS.grid;
  ctx.lineWidth = 1;
  ctx.stroke();
}

function scaleBar(ctx, scale, height) {
  const goal = 60 / scale;
  const power = 10 ** Math.floor(Math.log10(goal));
  const steps = [1, 2, 5];
  const magnitude = (steps.findLast(step => step * power <= goal) ?? 1) * power;
  const span = scale * magnitude;
  const x = 15;
  const y = height - 17;
  line(ctx, x, y, x + span, y, COLORS.secondary, 1.2);
  line(ctx, x, y - 3, x, y + 3, COLORS.secondary, 1.2);
  line(ctx, x + span, y - 3, x + span, y + 3, COLORS.secondary, 1.2);
  const digits = Math.max(0, -Math.floor(Math.log10(magnitude)));
  label(ctx, number(magnitude, digits) + " m", x + span + 7, y, { color: COLORS.secondary, size: 11 });
}

function drawTrail(ctx, trail, endPosition, project) {
  const points = [...trail, endPosition];
  if (points.length < 2) return;
  let previous = project(points[0]);
  for (let i = 1; i < points.length; i++) {
    const current = project(points[i]);
    const opacity = .055 + .58 * i / points.length;
    line(ctx, ...previous, ...current, "rgba(255, 192, 120, " + opacity + ")", 1.8);
    previous = current;
  }
}

function particle(ctx, x, y) {
  disk(ctx, x, y, 12, "rgba(255, 192, 120, .15)");
  disk(ctx, x, y, 6.5, COLORS.amber);
  disk(ctx, x - 2, y - 2, 1.5, "#fff4df");
}

function drawRing(ctx, width, height, run, showTrail) {
  const [X, theta] = run.state;
  const {a} = run.parameters;
  const half = a + run.travel + Math.max(.9*a, .35);
  const depth = .46*a;
  const {yaw, elevation} = run.camera;
  const cy = Math.cos(yaw), sy = Math.sin(yaw), ce = Math.cos(elevation), se = Math.sin(elevation);
  const scale = Math.min((width-52)/(2*(Math.abs(cy)*half+Math.abs(sy)*depth+.08*a)),
                         (height-76)/(2*(1.24*a*ce+Math.abs(sy)*half*se+Math.abs(cy)*depth*se)));
  const project = ([x,y,z]) => [width/2+scale*(cy*x+sy*z), height*.49-scale*(ce*y-se*(-sy*x+cy*z))];
  const segment = (p,q,color,w=1) => line(ctx,...project(p),...project(q),color,w);
  function path(points, color, w=1) {
    ctx.beginPath();ctx.moveTo(...project(points[0]));
    for(const p of points.slice(1))ctx.lineTo(...project(p));
    ctx.strokeStyle=color;ctx.lineWidth=w;ctx.stroke();
  }
  // Fixed guide: the ring's centre translates on x, and the bead stays in z=0.
  const floor=-1.12*a;
  for(let i=0;i<=12;i++){
    const x=-half+2*half*i/12;
    segment([x,floor,-depth],[x,floor,depth],"#31475b");
  }
  for(let i=0;i<=4;i++){
    const z=-depth+2*depth*i/4;
    segment([-half,floor,z],[half,floor,z],"#31475b");
  }
  ctx.setLineDash([4,5]);
  segment([-half,0,0],[half,0,0],COLORS.axis);
  segment([0,-a,0],[0,1.14*a,0],COLORS.axis);
  ctx.setLineDash([]);
  const refLabel=project([0,-1.20*a,0]);
  label(ctx,"X = 0",refLabel[0],refLabel[1]+6,{color:COLORS.secondary,align:"center",size:11});
  // Wall plates with physical depth. Springs are rendered as 3D coils.
  for(const x of [-half,half]){
    const corners=[[x,floor,-depth],[x,.72*a,-depth],[x,.72*a,depth],[x,floor,depth]];
    ctx.beginPath();ctx.moveTo(...project(corners[0]));for(const p of corners.slice(1))ctx.lineTo(...project(p));ctx.closePath();
    ctx.fillStyle="#25394c";ctx.fill();ctx.strokeStyle="#7691a8";ctx.lineWidth=1.3;ctx.stroke();
    for(let i=0;i<7;i++){const y=floor+(1.84*a)*i/7;segment([x,y,-depth],[x,y,depth],"#526c83",.8);}
  }
  if(showTrail)drawTrail(ctx,run.trail,run.model.position(run.state,run.parameters),project);
  function coil(start,end){
    const points=[[start,0,0]], length=end-start, r=Math.min(.12*a,length*.25);
    const tail=.1*length;
    points.push([start+tail,0,0]);
    for(let i=0;i<=180;i++){
      const u=i/180,phase=TAU*10*u;
      points.push([start+tail+(length-2*tail)*u,r*Math.sin(phase),r*Math.cos(phase)]);
    }
    points.push([end-tail,0,0],[end,0,0]);path(points,"#9eb9ce",1.7);
    label(ctx,"k",...project([(start+end)/2,.24*a,0]),{color:COLORS.secondary,align:"center"});
  }
  coil(-half,X-a);coil(X+a,half);
  const ring=Array.from({length:181},(_,i)=>[X+a*Math.sin(TAU*i/180),-a*Math.cos(TAU*i/180),0]);
  path(ring,"#203b4c",7);path(ring,COLORS.blue,3);
  const centre=[X,0,0], point=run.model.position(run.state,run.parameters);
  disk(ctx,...project(centre),3,COLORS.blue);
  ctx.setLineDash([4,4]);segment(centre,[X,-a,0],COLORS.axis);segment(centre,point,COLORS.secondary);ctx.setLineDash([]);
  const signed=Math.atan2(Math.sin(theta),Math.cos(theta));
  if(Math.abs(signed)>.008){
    const arc=Array.from({length:51},(_,i)=>[X+.34*a*Math.sin(signed*i/50),-.34*a*Math.cos(signed*i/50),0]);
    path(arc,COLORS.amber,2.4);
    // Offset the angle label; a short leader identifies the arc even at small angles.
    const ap=project([X+.34*a*Math.sin(signed/2),-.34*a*Math.cos(signed/2),0]);
    const lc=project([X+(.48*a)*(signed>0?1:-1),-.39*a,0]);
    line(ctx,ap[0],ap[1],lc[0]-(signed>0?9:-9),lc[1],COLORS.amber,1.1);
    label(ctx,"θ",lc[0],lc[1],{color:COLORS.amber,align:"center",size:15});
  }
  label(ctx,"M",...project([X-.38*a,.61*a,0]),{color:COLORS.blue,align:"center",size:17,weight:700});
  if(!run.video && Math.abs(X)*scale>9){
    const p=project([0,1.18*a,0]),q=project([X,1.18*a,0]);arrow(ctx,...p,...q,COLORS.blue);
    label(ctx,"X",(p[0]+q[0])/2,(p[1]+q[1])/2-10,{color:COLORS.blue,align:"center"});
  }
  const [px,py]=project(point);particle(ctx,px,py);label(ctx,"m",px+12,py-12,{color:COLORS.amber});
  arrow(ctx,width-25,20,width-25,50,COLORS.secondary);label(ctx,"g",width-33,35,{align:"right",color:COLORS.secondary});
  scaleBar(ctx,scale,height);
}

function plotDomain(points, index, minimumSpan) {
  let min = Infinity;
  let max = -Infinity;
  for (const point of points) {
    min = Math.min(min, point[index]);
    max = Math.max(max, point[index]);
  }
  const middle = (min + max) / 2;
  const spread = Math.max(max - min, minimumSpan) * 1.16;
  const power = 10 ** Math.floor(Math.log10(spread / 2));
  const step = ([1, 2, 5, 10].find(value => value * power >= spread / 2) ?? 10) * power;
  const bottom = Math.floor((middle - spread / 2) / step) * step;
  const top = Math.ceil((middle + spread / 2) / step) * step;
  return { bottom, top, step };
}

function drawHistory(ctx, width, height, run) {
  ctx.clearRect(0, 0, width, height);
  const now = run.tick * RECORD_INTERVAL;
  const recent = [now, ...run.model.series(run.state)];
  const points = run.history[run.history.length - 1][0] === now ? run.history : [...run.history, recent];
  const start = Math.max(0, now - HISTORY_SECONDS);
  const left = 56;
  const right = width - 14;
  const plotHeight = (height - 48) / 2;
  const toX = time => left + (time - start) / HISTORY_SECONDS * (right - left);
  const palette = [COLORS.plotBlue, COLORS.plotAmber];

  for (let j = 0; j < 2; j++) {
    const index = j + 1;
    const top = 14 + j * (plotHeight + 12);
    const bottom = top + plotHeight;
    const limits = plotDomain(points, index, run.model.minimumPlotSpan[j]);
    const toY = value => bottom - (value - limits.bottom) / (limits.top - limits.bottom) * plotHeight;
    const digits = Math.max(0, -Math.floor(Math.log10(limits.step) + 1e-9));
    for (let level = limits.bottom; level <= limits.top + limits.step / 100; level += limits.step) {
      const y = toY(level);
      const isZero = Math.abs(level) < limits.step / 1e6;
      line(ctx, left, y, right, y, isZero ? "#bbcad5" : "#e3e9ee");
      label(ctx, number(level, digits), left - 6, y, { color: "#536779", size: 10, align: "right" });
    }

    for (let i = 0; i <= 4; i++) {
      const x = toX(start + i * HISTORY_SECONDS / 4);
      line(ctx, x, top, x, bottom, "#e3e9ee");
    }
    label(ctx, run.model.seriesLabels[j], left + 6, top - 7, { color: palette[j], size: 11, weight: 650 });
    ctx.save();
    ctx.beginPath();
    ctx.rect(left - 1, top - 1, right - left + 2, plotHeight + 2);
    ctx.clip();
    ctx.strokeStyle = palette[j];
    ctx.lineWidth = 1.75;
    ctx.beginPath();
    for (const [i, point] of points.entries()) {
      const x = toX(point[0]);
      const y = toY(point[index]);
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
    disk(ctx, toX(recent[0]), toY(recent[index]), 3, palette[j]);
    ctx.restore();
  }

  for (let i = 0; i <= 4; i++) {
    const time = start + i * HISTORY_SECONDS / 4;
    label(ctx, number(time, start === 0 ? 0 : 1), toX(time), height - 13,
      { color: "#536779", size: 10, align: "center" });
  }
  label(ctx, "t (s)", 2, height - 13, { color: "#536779", size: 10 });
}

