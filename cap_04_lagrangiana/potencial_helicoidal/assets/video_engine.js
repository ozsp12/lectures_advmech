
"use strict";
const TAU = 2 * Math.PI;
const RECORD_INTERVAL = 1 / 60;
const MAX_TRIAL_STEP = 1 / 240;
const HISTORY_SECONDS = 12;
const TRAIL_SECONDS = 5;
const CAMERA = { yaw: -.55, elevation: .32 };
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

function helixDerivative([x, y, z, vx, vy, vz], p) {
  const kappa = TAU / p.b;
  const cosine = Math.cos(kappa * z);
  const sine = Math.sin(kappa * z);
  const slope = p.U0 / p.m;
  return [vx, vy, vz, -slope * cosine, -slope * sine, slope * kappa * (x * sine - y * cosine)];
}

function helixEnergy([x, y, z, vx, vy, vz], p) {
  const phase = TAU * z / p.b;
  const potential = p.U0 * (x * Math.cos(phase) + y * Math.sin(phase));
  return p.m * (vx * vx + vy * vy + vz * vz) / 2 + potential;
}

function helixCharge([x, y, , vx, vy, vz], p) {
  return p.m * (x * vy - y * vx + p.b * vz / TAU);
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

const orbitBase = {
  m: 1, U0: .6, b: 7.5, x0: .6, y0: 0, z0: 0, vx0: 0, vy0: .6, vz0: 7.5 / TAU
};

const MODEL = {
    derivative: helixDerivative,
    energy: helixEnergy,
    charge: helixCharge,
    stepLimit: ([x, y, , , , vz], p) => {
      const kappa = TAU / p.b;
      const phaseRate = kappa * Math.abs(vz);
      const localRate = kappa * Math.sqrt(Math.abs(p.U0 / p.m) * Math.hypot(x, y));
      return .15 / Math.max(1, phaseRate, localRate);
    },
    initial: p => [p.x0, p.y0, p.z0, p.vx0, p.vy0, p.vz0],
    position: state => state.slice(0, 3),
    series: ([x, y, z]) => [Math.hypot(x, y), z],
    seriesLabels: ["ρ (m)", "z (m)"],
    minimumPlotSpan: [.1, .5],
    controls: [
      [
        ["m", "m", "kg", "Particle mass", .05, 20],
        ["U0", "U₀", "N", "Potential coefficient", -20, 20],
        ["b", "b", "m", "Helical pitch", .5, 20]
      ],
      [
        ["x0", "x₀", "m", "Initial x position", -10, 10],
        ["vx0", "ẋ₀", "m/s", "Initial x velocity", -15, 15],
        ["y0", "y₀", "m", "Initial y position", -10, 10],
        ["vy0", "ẏ₀", "m/s", "Initial y velocity", -15, 15],
        ["z0", "z₀", "m", "Initial z position", -10, 10],
        ["vz0", "ż₀", "m/s", "Initial z velocity", -15, 15]
      ]
    ],
    presets: [
      ["Exact helix", orbitBase],
      ["Perturbed orbit", { ...orbitBase, vy0: .64 }],
      ["General perturbation", { ...orbitBase, y0: .16, vx0: .18, vy0: .47, vz0: 1.28 }],
      ["Launch on axis", { ...orbitBase, x0: 0, vy0: .4 }]
    ],
    title: "Three-dimensional view",
    structureLabel: "Phase curve at initial radius (reference)",
    sceneAria: "Particle in the helical potential. Drag or use the arrow keys to orbit.",
    note: "Drag the 3D view or use arrow keys with the canvas focused.",
    metrics: [["Time t", "s"], ["Axial position z", "m"], ["|ΔE|", "J"], ["|ΔΛ|", "kg·m²/s"]]
};

function newRun(model, parameters, presetIndex, camera = { ...CAMERA }) {
  const state = model.initial(parameters);
  const energy = model.energy(state, parameters);
  const charge = model.charge?.(state, parameters);
  return {
    model, parameters, presetIndex, state, energy, charge, camera,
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

function helixCamera(width, height, run, showTrail) {
  const position = run.model.position(run.state, run.parameters);
  const { b } = run.parameters;
  const { yaw, elevation } = run.camera;
  const zFocus = position[2];
  const halfSpan = .6 * b;
  let radialExtent = Math.max(1.45, Math.hypot(position[0], position[1]));
  if (showTrail) {
    for (const [x, y, z] of run.trail) {
      if (Math.abs(z - zFocus) <= halfSpan) radialExtent = Math.max(radialExtent, Math.hypot(x, y));
    }
  }
  const [cosYaw, sinYaw] = [Math.cos(yaw), Math.sin(yaw)];
  const [cosElevation, sinElevation] = [Math.cos(elevation), Math.sin(elevation)];
  const scale = Math.min(
    (height - 67) / (2 * (halfSpan * cosElevation + radialExtent * sinElevation)),
    (width - 66) / (2 * radialExtent)
  );
  const project = ([x, y, z]) => {
    const horizontal = sinYaw * x + cosYaw * y;
    const depth = cosYaw * x - sinYaw * y;
    const vertical = (z - zFocus) * cosElevation - depth * sinElevation;
    return [width / 2 + scale * horizontal, height * .49 - scale * vertical];
  };
  return { project, scale, zMin: zFocus - halfSpan, zMax: zFocus + halfSpan };
}

function drawPhaseCurve(ctx, project, zMin, zMax, pitch, radius) {
  const phasePosition = z => [radius * Math.cos(TAU * z / pitch), radius * Math.sin(TAU * z / pitch), z];
  let previous = project(phasePosition(zMin));
  for (let i = 1; i <= 144; i++) {
    const z = zMin + (zMax - zMin) * i / 144;
    const current = project(phasePosition(z));
    line(ctx, ...previous, ...current, "rgba(145, 217, 237, .75)", 1.8);
    previous = current;
  }
}

function drawCrossSection(ctx, width, height, position, referenceRadius) {
  const [x, y] = position;
  const radius = 39;
  const cx = width - 65;
  const cy = height - 66;
  disk(ctx, cx, cy, radius + 13, "#122437");
  const scale = radius / Math.max(1.2, Math.hypot(x, y) * 1.12);
  ctx.beginPath();
  ctx.arc(cx, cy, scale*referenceRadius, 0, TAU);
  ctx.strokeStyle = COLORS.axis;
  ctx.lineWidth = 1;
  ctx.stroke();
  arrow(ctx, cx - radius, cy, cx + radius, cy, COLORS.axis, 1, 4);
  arrow(ctx, cx, cy + radius, cx, cy - radius, COLORS.axis, 1, 4);
  label(ctx, "x", cx + radius + 4, cy - 6, { size: 11, color: COLORS.secondary });
  label(ctx, "y", cx + 6, cy - radius - 4, { size: 11, color: COLORS.secondary });
  disk(ctx, cx + x * scale, cy - y * scale, 4, COLORS.amber);
  label(ctx, "xy projection", cx, height - 8, { align: "center", size: 10, color: COLORS.secondary });
}

function drawHelix(ctx, width, height, run, showTrail) {
  const { project, scale, zMin, zMax } = helixCamera(width, height, run, showTrail);
  const position = run.model.position(run.state, run.parameters);
  const base = project([0, 0, zMin]);
  const top = project([0, 0, zMax]);
  const zGrid = zMin + (zMax - zMin) * .045;
  ctx.setLineDash([3, 6]);
  for (let i = 0; i < 4; i++) {
    const phi = TAU * i / 4;
    const R = Math.hypot(run.parameters.x0, run.parameters.y0) || .6;
    const [x, y] = [R*Math.cos(phi), R*Math.sin(phi)];
    line(ctx, ...project([x, y, zMin]), ...project([x, y, zMax]), "#2b4157");
  }
  ctx.setLineDash([]);

  ctx.beginPath();
  for (let i = 0; i <= 72; i++) {
    const phi = TAU * i / 72;
    const R = Math.hypot(run.parameters.x0, run.parameters.y0) || .6;
    const point = project([R*Math.cos(phi), R*Math.sin(phi), zGrid]);
    if (i === 0) ctx.moveTo(...point);
    else ctx.lineTo(...point);
  }
  ctx.strokeStyle = COLORS.axis;
  ctx.lineWidth = 1;
  ctx.stroke();
  const reference = project([0, 0, zGrid]);
  const xTip = project([1.35, 0, zGrid]);
  const yTip = project([0, 1.35, zGrid]);
  arrow(ctx, ...reference, ...xTip, COLORS.axis, 1, 5);
  arrow(ctx, ...reference, ...yTip, COLORS.axis, 1, 5);
  label(ctx, "x", xTip[0] + 6, xTip[1], { size: 11, color: COLORS.secondary });
  label(ctx, "y", yTip[0] + 5, yTip[1] + 7, { size: 11, color: COLORS.secondary });
  arrow(ctx, ...base, ...top, COLORS.axis, 1, 6);
  label(ctx, "z", top[0] + 9, top[1], { size: 12, color: COLORS.secondary });

  drawPhaseCurve(ctx, project, zMin, zMax, run.parameters.b, Math.hypot(run.parameters.x0, run.parameters.y0) || .6);
  if (showTrail) {
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, 14, width, height - 42);
    ctx.clip();
    drawTrail(ctx, run.trail, position, project);
    ctx.restore();
  }
  particle(ctx, ...project(position));
  if (width > 510) drawCrossSection(ctx, width, height, position, Math.hypot(run.parameters.x0, run.parameters.y0) || .6);
  scaleBar(ctx, scale, height);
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

