import { compile, fmt, niceStep } from './expr.js'

const INK = '#14202b'
const GRID = '#e3e8ee'
const AXIS = '#7b8794'
// Series colours in fixed order; picked to stay apart for colour-blind viewers too.
export const SERIES = ['#2563eb', '#e8590c', '#0f9d7a', '#9333ea']

function arrow(c, x1, y1, x2, y2, color, width = 3) {
  const angle = Math.atan2(y2 - y1, x2 - x1)
  const head = Math.max(9, width * 3.4)
  c.strokeStyle = c.fillStyle = color
  c.lineWidth = width
  c.lineCap = 'round'
  c.beginPath()
  c.moveTo(x1, y1)
  c.lineTo(x2 - Math.cos(angle) * head * 0.6, y2 - Math.sin(angle) * head * 0.6)
  c.stroke()
  c.beginPath()
  c.moveTo(x2, y2)
  c.lineTo(x2 - head * Math.cos(angle - 0.42), y2 - head * Math.sin(angle - 0.42))
  c.lineTo(x2 - head * Math.cos(angle + 0.42), y2 - head * Math.sin(angle + 0.42))
  c.closePath()
  c.fill()
}

function label(c, text, x, y, color = INK, size = 15, align = 'center') {
  c.font = `600 ${size}px "Onest Variable", system-ui, sans-serif`
  c.textAlign = align
  c.textBaseline = 'middle'
  c.lineWidth = 4
  c.strokeStyle = '#fff'
  c.strokeText(text, x, y)
  c.fillStyle = color
  c.fillText(text, x, y)
}

function dot(c, x, y, r, color) {
  c.beginPath()
  c.arc(x, y, r, 0, Math.PI * 2)
  c.fillStyle = color
  c.fill()
}

/* ---------- 2D graph ---------- */
function plot(c, w, h, t, v) {
  const pad = { l: 46, r: 16, t: 16, b: 36 }
  const [x0, x1] = v.x
  const fns = v.curves.map((curve) => compile(curve.fn))
  const N = 240
  const samples = fns.map((fn) =>
    Array.from({ length: N + 1 }, (_, i) => {
      const x = x0 + ((x1 - x0) * i) / N
      const y = fn({ x })
      return [x, Number.isFinite(y) ? y : null]
    }),
  )
  let [y0, y1] = v.y ?? [Infinity, -Infinity]
  if (!v.y) {
    for (const row of samples) for (const [, y] of row) if (y !== null && Math.abs(y) < 1e4) {
      y0 = Math.min(y0, y)
      y1 = Math.max(y1, y)
    }
    if (!Number.isFinite(y0)) [y0, y1] = [-1, 1]
    if (y1 - y0 < 1e-9) [y0, y1] = [y0 - 1, y1 + 1]
    const m = (y1 - y0) * 0.08
    y0 -= m
    y1 += m
  }
  const X = (x) => pad.l + ((x - x0) / (x1 - x0)) * (w - pad.l - pad.r)
  const Y = (y) => h - pad.b - ((y - y0) / (y1 - y0)) * (h - pad.t - pad.b)
  c.font = '500 12px "Onest Variable", system-ui, sans-serif'
  c.lineWidth = 1
  const sx = niceStep(x1 - x0)
  const sy = niceStep(y1 - y0, 6)
  c.textAlign = 'center'
  c.textBaseline = 'top'
  for (let x = Math.ceil(x0 / sx) * sx; x <= x1 + 1e-9; x += sx) {
    c.strokeStyle = GRID
    c.beginPath(); c.moveTo(X(x), pad.t); c.lineTo(X(x), h - pad.b); c.stroke()
    c.fillStyle = AXIS
    c.fillText(fmt(x), X(x), h - pad.b + 6)
  }
  c.textAlign = 'right'
  c.textBaseline = 'middle'
  for (let y = Math.ceil(y0 / sy) * sy; y <= y1 + 1e-9; y += sy) {
    c.strokeStyle = GRID
    c.beginPath(); c.moveTo(pad.l, Y(y)); c.lineTo(w - pad.r, Y(y)); c.stroke()
    c.fillStyle = AXIS
    c.fillText(fmt(y), pad.l - 7, Y(y))
  }
  c.strokeStyle = AXIS
  c.lineWidth = 1.5
  const ax = Math.min(Math.max(0, x0), x1)
  const ay = Math.min(Math.max(0, y0), y1)
  c.beginPath(); c.moveTo(pad.l, Y(ay)); c.lineTo(w - pad.r, Y(ay)); c.stroke()
  c.beginPath(); c.moveTo(X(ax), pad.t); c.lineTo(X(ax), h - pad.b); c.stroke()
  label(c, v.xlabel, w - pad.r - 10, Y(ay) - 13, AXIS, 13)
  label(c, v.ylabel, X(ax) + 14, pad.t + 8, AXIS, 13)

  // The curves draw themselves from left to right, then a point keeps travelling along them.
  const cycle = (t % 7) / 7
  const reveal = Math.min(1, cycle / 0.45)
  c.save()
  c.beginPath()
  c.rect(pad.l, pad.t, w - pad.l - pad.r, h - pad.t - pad.b)
  c.clip()
  samples.forEach((row, k) => {
    c.strokeStyle = SERIES[k % SERIES.length]
    c.lineWidth = 3
    c.lineJoin = 'round'
    c.beginPath()
    let pen = false
    const upto = Math.floor(reveal * N)
    for (let i = 0; i <= upto; i++) {
      const [x, y] = row[i]
      if (y === null || y < y0 - (y1 - y0) || y > y1 + (y1 - y0)) { pen = false; continue }
      if (pen) c.lineTo(X(x), Y(y)); else c.moveTo(X(x), Y(y))
      pen = true
    }
    c.stroke()
    const [px, py] = row[Math.min(N, Math.floor((reveal < 1 ? reveal : (cycle - 0.45) / 0.55) * N))]
    if (py !== null) {
      dot(c, X(px), Y(py), 7, '#fff')
      dot(c, X(px), Y(py), 5, SERIES[k % SERIES.length])
    }
  })
  c.restore()
  v.curves.forEach((curve, k) => {
    if (!curve.label && v.curves.length < 2) return
    const text = curve.label || `y = ${curve.fn}`
    dot(c, pad.l + 16, pad.t + 14 + k * 20, 5, SERIES[k % SERIES.length])
    label(c, text, pad.l + 28, pad.t + 14 + k * 20, INK, 13, 'left')
  })
}

/* ---------- 3D surface (rotating wireframe) ---------- */
function surface(c, w, h, t, v) {
  const fn = compile(v.fn)
  const [a, b] = v.range
  const N = 22
  const grid = []
  let lo = Infinity
  let hi = -Infinity
  for (let i = 0; i <= N; i++) {
    grid.push([])
    for (let j = 0; j <= N; j++) {
      const x = a + ((b - a) * i) / N
      const y = a + ((b - a) * j) / N
      let z = fn({ x, y })
      if (!Number.isFinite(z)) z = 0
      lo = Math.min(lo, z)
      hi = Math.max(hi, z)
      grid[i].push(z)
    }
  }
  const span = hi - lo || 1
  const yaw = t * 0.35 + 0.6
  const tilt = 0.95
  const scale = Math.min(w, h) * 0.36
  const project = (i, j) => {
    const x = (i / N - 0.5) * 2
    const y = (j / N - 0.5) * 2
    const z = ((grid[i][j] - lo) / span - 0.5) * 1.1
    const rx = x * Math.cos(yaw) - y * Math.sin(yaw)
    const ry = x * Math.sin(yaw) + y * Math.cos(yaw)
    return [w / 2 + rx * scale, h / 2 + (ry * Math.cos(tilt) - z * Math.sin(tilt)) * scale, ry]
  }
  // Paint far cells first so the near side covers them.
  const cells = []
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const pts = [project(i, j), project(i + 1, j), project(i + 1, j + 1), project(i, j + 1)]
    const height = (grid[i][j] + grid[i + 1][j + 1]) / 2
    cells.push({ pts, depth: pts[0][2] + pts[2][2], k: (height - lo) / span })
  }
  cells.sort((p, q) => p.depth - q.depth)
  for (const cell of cells) {
    c.beginPath()
    cell.pts.forEach(([x, y], n) => (n ? c.lineTo(x, y) : c.moveTo(x, y)))
    c.closePath()
    // One hue, light to dark with height: magnitude reads as lightness.
    c.fillStyle = `hsl(221 78% ${88 - cell.k * 50}%)`
    c.fill()
    c.strokeStyle = 'rgb(255 255 255 / 0.55)'
    c.lineWidth = 0.8
    c.stroke()
  }
  label(c, `z = ${v.fn}`, w / 2, 18, INK, 14)
  label(c, `min ${fmt(lo)}   max ${fmt(hi)}`, w / 2, h - 14, AXIS, 12)
}

/* ---------- 1D number line ---------- */
function numberline(c, w, h, t, v) {
  const [a, b] = v.range
  const pad = 40
  const y = h * 0.58
  const X = (x) => pad + ((x - a) / (b - a)) * (w - 2 * pad)
  const grow = Math.min(1, (t % 6) / 1.6)
  v.intervals.forEach(([p, q], k) => {
    c.strokeStyle = SERIES[k % SERIES.length]
    c.globalAlpha = 0.35
    c.lineWidth = 16
    c.lineCap = 'round'
    c.beginPath(); c.moveTo(X(p), y); c.lineTo(X(p) + (X(q) - X(p)) * grow, y); c.stroke()
    c.globalAlpha = 1
  })
  arrow(c, pad - 22, y, w - pad + 22, y, AXIS, 2.5)
  const step = niceStep(b - a, 10)
  c.font = '500 13px "Onest Variable", system-ui, sans-serif'
  c.textAlign = 'center'
  c.textBaseline = 'top'
  for (let x = Math.ceil(a / step) * step; x <= b + 1e-9; x += step) {
    c.strokeStyle = AXIS
    c.lineWidth = 1.5
    c.beginPath(); c.moveTo(X(x), y - 7); c.lineTo(X(x), y + 7); c.stroke()
    c.fillStyle = AXIS
    c.fillText(fmt(x), X(x), y + 12)
  }
  v.marks.forEach((mark, k) => {
    const bounce = Math.sin(t * 2.4 + k) * 3
    const color = SERIES[(k + 1) % SERIES.length]
    dot(c, X(mark.at), y, 9, '#fff')
    dot(c, X(mark.at), y, 7, color)
    label(c, mark.label || fmt(mark.at), X(mark.at), y - 30 + bounce, color, 17)
  })
}

/* ---------- Bar chart ---------- */
function chart(c, w, h, t, v) {
  const pad = { l: 16, r: 16, t: 30, b: 44 }
  const top = Math.max(...v.values, 1e-9)
  const grow = Math.min(1, (t % 8) / 1.2)
  const ease = 1 - (1 - grow) ** 3
  const slot = (w - pad.l - pad.r) / v.values.length
  const bar = Math.min(slot * 0.62, 90)
  c.strokeStyle = AXIS
  c.lineWidth = 1.5
  c.beginPath(); c.moveTo(pad.l, h - pad.b); c.lineTo(w - pad.r, h - pad.b); c.stroke()
  v.values.forEach((value, i) => {
    const x = pad.l + slot * i + (slot - bar) / 2
    const full = ((h - pad.t - pad.b) * value) / top
    const height = full * ease
    c.fillStyle = SERIES[0]
    c.beginPath()
    c.roundRect(x, h - pad.b - height, bar, height, [5, 5, 0, 0])
    c.fill()
    label(c, `${fmt(value * ease)}${v.unit ? ` ${v.unit}` : ''}`, x + bar / 2, h - pad.b - height - 13, INK, 13)
    const text = v.labels[i].length > 14 ? `${v.labels[i].slice(0, 13)}…` : v.labels[i]
    label(c, text, x + bar / 2, h - pad.b + 16, AXIS, 12)
  })
}

/* ---------- Ready animated scenes ---------- */
const BLUE = SERIES[0]
const ORANGE = SERIES[1]
const GREEN = SERIES[2]
const VIOLET = SERIES[3]

const SCENES = {
  vectors(c, w, h, t) {
    const ox = w * 0.24
    const oy = h * 0.74
    const L = Math.min(w, h) * 0.42
    const angle = 0.45 + (Math.sin(t * 0.6) + 1) * 0.55
    const f1 = [L, 0]
    const f2 = [L * 0.8 * Math.cos(angle), -L * 0.8 * Math.sin(angle)]
    c.setLineDash([6, 6])
    c.strokeStyle = AXIS
    c.lineWidth = 1.5
    c.beginPath()
    c.moveTo(ox + f1[0], oy + f1[1]); c.lineTo(ox + f1[0] + f2[0], oy + f2[1])
    c.moveTo(ox + f2[0], oy + f2[1]); c.lineTo(ox + f1[0] + f2[0], oy + f2[1])
    c.stroke()
    c.setLineDash([])
    arrow(c, ox, oy, ox + f1[0], oy, BLUE, 4)
    arrow(c, ox, oy, ox + f2[0], oy + f2[1], GREEN, 4)
    arrow(c, ox, oy, ox + f1[0] + f2[0], oy + f2[1], ORANGE, 5)
    label(c, 'F₁', ox + f1[0] * 0.6, oy + 20, BLUE, 18)
    label(c, 'F₂', ox + f2[0] * 0.5 - 18, oy + f2[1] * 0.5 - 8, GREEN, 18)
    label(c, 'R', ox + (f1[0] + f2[0]) * 0.62, oy + f2[1] * 0.62 - 20, ORANGE, 20)
    c.strokeStyle = AXIS
    c.beginPath(); c.arc(ox, oy, 34, -angle, 0); c.stroke()
    label(c, `α = ${Math.round((angle * 180) / Math.PI)}°`, ox + 70, oy - 20, AXIS, 14)
    dot(c, ox, oy, 6, INK)
  },
  circular(c, w, h, t) {
    const cx = w / 2
    const cy = h / 2
    const r = Math.min(w, h) * 0.33
    const a = t * 1.3
    const x = cx + r * Math.cos(a)
    const y = cy + r * Math.sin(a)
    c.strokeStyle = GRID; c.lineWidth = 3
    c.beginPath(); c.arc(cx, cy, r, 0, Math.PI * 2); c.stroke()
    c.strokeStyle = AXIS; c.lineWidth = 1.5; c.setLineDash([5, 5])
    c.beginPath(); c.moveTo(cx, cy); c.lineTo(x, y); c.stroke(); c.setLineDash([])
    arrow(c, x, y, x - Math.sin(a) * r * 0.55, y + Math.cos(a) * r * 0.55, BLUE, 4)
    arrow(c, x, y, x - Math.cos(a) * r * 0.5, y - Math.sin(a) * r * 0.5, ORANGE, 4)
    label(c, 'v', x - Math.sin(a) * r * 0.66, y + Math.cos(a) * r * 0.66, BLUE, 19)
    label(c, 'a', x - Math.cos(a) * r * 0.62, y - Math.sin(a) * r * 0.62, ORANGE, 19)
    label(c, 'r', (cx + x) / 2 + 12, (cy + y) / 2 - 12, AXIS, 16)
    dot(c, cx, cy, 5, AXIS)
    dot(c, x, y, 13, INK)
  },
  projectile(c, w, h, t) {
    const ground = h * 0.84
    const x0 = w * 0.1
    const range = w * 0.78
    const peak = h * 0.6
    const p = (t % 4) / 3.2
    c.strokeStyle = AXIS; c.lineWidth = 2
    c.beginPath(); c.moveTo(0, ground); c.lineTo(w, ground); c.stroke()
    c.strokeStyle = GRID; c.lineWidth = 3; c.setLineDash([7, 7])
    c.beginPath()
    for (let i = 0; i <= 60; i++) {
      const q = i / 60
      const x = x0 + range * q
      const y = ground - 4 * peak * q * (1 - q)
      if (i) c.lineTo(x, y); else c.moveTo(x, y)
    }
    c.stroke(); c.setLineDash([])
    const q = Math.min(p, 1)
    const x = x0 + range * q
    const y = ground - 4 * peak * q * (1 - q)
    const vy = -(1 - 2 * q) * 70
    arrow(c, x, y, x + 62, y, BLUE, 3.5)
    if (Math.abs(vy) > 8) arrow(c, x, y, x, y + vy, GREEN, 3.5)
    arrow(c, x, y, x, y + 46, ORANGE, 3)
    label(c, 'vₓ', x + 76, y, BLUE, 16)
    label(c, 'g', x + 14, y + 52, ORANGE, 16)
    dot(c, x, y, 11, INK)
  },
  pendulum(c, w, h, t) {
    const px = w / 2
    const py = h * 0.1
    const L = h * 0.66
    const a = 0.6 * Math.cos(t * 1.8)
    const x = px + L * Math.sin(a)
    const y = py + L * Math.cos(a)
    c.strokeStyle = AXIS; c.lineWidth = 4
    c.beginPath(); c.moveTo(px - 70, py); c.lineTo(px + 70, py); c.stroke()
    c.setLineDash([5, 6]); c.lineWidth = 1.5
    c.beginPath(); c.moveTo(px, py); c.lineTo(px, py + L + 20); c.stroke(); c.setLineDash([])
    c.strokeStyle = INK; c.lineWidth = 2.5
    c.beginPath(); c.moveTo(px, py); c.lineTo(x, y); c.stroke()
    arrow(c, x, y, x, y + 58, ORANGE, 3.5)
    arrow(c, x, y, x - Math.sin(a) * 60, y - Math.cos(a) * 60, BLUE, 3.5)
    label(c, 'mg', x + 22, y + 52, ORANGE, 16)
    label(c, 'T', x - Math.sin(a) * 72 + 14, y - Math.cos(a) * 72, BLUE, 16)
    dot(c, x, y, 16, INK)
  },
  wave(c, w, h, t) {
    const mid = h / 2
    const amp = h * 0.26
    const k = (Math.PI * 4) / w
    c.strokeStyle = AXIS; c.lineWidth = 1.5
    c.beginPath(); c.moveTo(0, mid); c.lineTo(w, mid); c.stroke()
    c.strokeStyle = BLUE; c.lineWidth = 4
    c.beginPath()
    for (let x = 0; x <= w; x += 4) {
      const y = mid - amp * Math.sin(k * x - t * 2.4)
      if (x) c.lineTo(x, y); else c.moveTo(x, y)
    }
    c.stroke()
    for (let i = 1; i < 9; i++) {
      const x = (w * i) / 9
      dot(c, x, mid - amp * Math.sin(k * x - t * 2.4), 6, ORANGE)
    }
    const lx = w * 0.25
    arrow(c, lx, mid + amp + 26, lx + w / 2, mid + amp + 26, AXIS, 2)
    arrow(c, lx + w / 2, mid + amp + 26, lx, mid + amp + 26, AXIS, 2)
    label(c, 'λ', lx + w / 4, mid + amp + 12, INK, 18)
    label(c, 'A', 22, mid - amp / 2, GREEN, 18)
  },
  orbit(c, w, h, t) {
    const cx = w / 2
    const cy = h / 2
    const rx = w * 0.36
    const ry = h * 0.3
    const a = t * 0.9
    const x = cx + rx * Math.cos(a)
    const y = cy + ry * Math.sin(a)
    c.strokeStyle = GRID; c.lineWidth = 2.5
    c.beginPath(); c.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); c.stroke()
    dot(c, cx, cy, Math.min(w, h) * 0.13, BLUE)
    dot(c, cx - 12, cy - 10, Math.min(w, h) * 0.05, '#8fb3f5')
    const d = Math.hypot(cx - x, cy - y)
    arrow(c, x, y, x + ((cx - x) / d) * 62, y + ((cy - y) / d) * 62, ORANGE, 3.5)
    arrow(c, x, y, x - Math.sin(a) * 58, y + Math.cos(a) * 48, GREEN, 3.5)
    label(c, 'F', x + ((cx - x) / d) * 78, y + ((cy - y) / d) * 78, ORANGE, 17)
    label(c, 'v', x - Math.sin(a) * 72, y + Math.cos(a) * 60, GREEN, 17)
    dot(c, x, y, 10, INK)
  },
  spring(c, w, h, t) {
    const wall = w * 0.1
    const y = h * 0.55
    const rest = w * 0.5
    const x = rest + Math.cos(t * 2.4) * w * 0.17
    c.fillStyle = GRID; c.fillRect(wall - 12, y - 70, 12, 140)
    c.strokeStyle = AXIS; c.lineWidth = 2
    c.beginPath(); c.moveTo(wall, y + 42); c.lineTo(w, y + 42); c.stroke()
    c.strokeStyle = INK; c.lineWidth = 3; c.lineJoin = 'round'
    c.beginPath(); c.moveTo(wall, y)
    const coils = 12
    for (let i = 1; i <= coils * 2; i++) {
      c.lineTo(wall + ((x - 40 - wall) * i) / (coils * 2 + 1), y + (i % 2 ? -18 : 18))
    }
    c.lineTo(x - 40, y); c.stroke()
    c.fillStyle = BLUE
    c.beginPath(); c.roundRect(x - 40, y - 40, 80, 80, 10); c.fill()
    label(c, 'm', x, y, '#fff', 20)
    c.setLineDash([5, 6]); c.strokeStyle = AXIS; c.lineWidth = 1.5
    c.beginPath(); c.moveTo(rest, y - 80); c.lineTo(rest, y + 60); c.stroke(); c.setLineDash([])
    if (Math.abs(x - rest) > 10) {
      arrow(c, x, y - 58, x + (rest - x) * 0.7, y - 58, ORANGE, 3.5)
      label(c, 'F = −kx', (x + rest) / 2, y - 80, ORANGE, 16)
    }
  },
  incline(c, w, h, t) {
    const a = 0.5
    const bx = w * 0.12
    const by = h * 0.86
    const len = w * 0.78
    const tx = bx + len * Math.cos(a)
    const ty = by - len * Math.sin(a)
    c.fillStyle = '#eef2f6'
    c.beginPath(); c.moveTo(bx, by); c.lineTo(tx, by); c.lineTo(tx, ty); c.closePath(); c.fill()
    c.strokeStyle = AXIS; c.lineWidth = 2; c.stroke()
    const p = 0.82 - ((t % 3.4) / 3.4) ** 2 * 0.62
    const x = bx + len * p * Math.cos(a)
    const y = by - len * p * Math.sin(a)
    c.save(); c.translate(x, y); c.rotate(-a)
    c.fillStyle = BLUE
    c.beginPath(); c.roundRect(-34, -50, 68, 50, 7); c.fill()
    c.restore()
    const gx = x - Math.sin(a) * 25
    const gy = y - Math.cos(a) * 25
    arrow(c, gx, gy, gx, gy + 70, ORANGE, 3.5)
    arrow(c, gx, gy, gx - Math.sin(a) * 64, gy - Math.cos(a) * 64, GREEN, 3.5)
    arrow(c, gx, gy, gx + Math.cos(a) * 46, gy - Math.sin(a) * 46, VIOLET, 3)
    label(c, 'mg', gx + 22, gy + 62, ORANGE, 16)
    label(c, 'N', gx - Math.sin(a) * 80, gy - Math.cos(a) * 80, GREEN, 16)
    label(c, 'Fᵢ', gx + Math.cos(a) * 62, gy - Math.sin(a) * 62, VIOLET, 16)
    label(c, 'α', bx + 58, by - 12, AXIS, 16)
  },
  freefall(c, w, h, t) {
    const p = (t % 2.6) / 2
    const top = h * 0.1
    const ground = h * 0.88
    c.strokeStyle = AXIS; c.lineWidth = 2
    c.beginPath(); c.moveTo(0, ground); c.lineTo(w, ground); c.stroke()
    for (let i = 0; i <= 5; i++) {
      const q = i / 5
      const y = top + (ground - top - 14) * q * q
      dot(c, w * 0.38, y, 9, i / 5 <= p ? '#c5d5f5' : 'transparent')
      if (i / 5 <= p) label(c, `t = ${i}`, w * 0.38 - 50, y, AXIS, 12)
    }
    const q = Math.min(p, 1)
    const y = top + (ground - top - 14) * q * q
    dot(c, w * 0.62, y, 14, INK)
    arrow(c, w * 0.62, y, w * 0.62, y + 18 + q * 80, BLUE, 3.5)
    label(c, 'v = gt', w * 0.62 + 52, y + 30, BLUE, 16)
    label(c, 'h = gt²/2', w * 0.82, h * 0.2, ORANGE, 16)
  },
  collision(c, w, h, t) {
    const y = h * 0.58
    const p = (t % 4) / 4
    const meet = 0.45
    const xa = p < meet ? w * 0.1 + (w * 0.32 * p) / meet : w * 0.42 + w * 0.08 * (p - meet)
    const xb = p < meet ? w * 0.56 : w * 0.56 + w * 0.42 * (p - meet)
    c.strokeStyle = AXIS; c.lineWidth = 2
    c.beginPath(); c.moveTo(0, y + 34); c.lineTo(w, y + 34); c.stroke()
    dot(c, xa, y, 34, BLUE); label(c, 'm₁', xa, y, '#fff', 18)
    dot(c, xb, y - 8, 26, ORANGE); label(c, 'm₂', xb, y - 8, '#fff', 16)
    if (p < meet) arrow(c, xa + 40, y - 54, xa + 110, y - 54, BLUE, 3.5)
    else {
      arrow(c, xa + 40, y - 54, xa + 62, y - 54, BLUE, 3)
      arrow(c, xb + 30, y - 54, xb + 110, y - 54, ORANGE, 3.5)
    }
    label(c, 'm₁v₁ + m₂v₂ = const', w / 2, h * 0.16, INK, 17)
  },
  lens(c, w, h, t) {
    const cx = w / 2
    const cy = h / 2
    const f = w * 0.16
    const ox = cx - f * (1.7 + Math.sin(t * 0.7) * 0.5)
    const oh = h * 0.2
    c.strokeStyle = AXIS; c.lineWidth = 1.5
    c.beginPath(); c.moveTo(10, cy); c.lineTo(w - 10, cy); c.stroke()
    c.fillStyle = 'rgb(37 99 235 / 0.18)'; c.strokeStyle = BLUE; c.lineWidth = 2
    c.beginPath(); c.ellipse(cx, cy, 13, h * 0.36, 0, 0, Math.PI * 2); c.fill(); c.stroke()
    dot(c, cx - f, cy, 4, INK); dot(c, cx + f, cy, 4, INK)
    label(c, 'F', cx - f, cy + 16, INK, 13); label(c, 'F', cx + f, cy + 16, INK, 13)
    const d = cx - ox
    const di = (d * f) / (d - f)
    const ih = (-oh * di) / d
    arrow(c, ox, cy, ox, cy - oh, GREEN, 4)
    c.strokeStyle = ORANGE; c.lineWidth = 2
    c.beginPath(); c.moveTo(ox, cy - oh); c.lineTo(cx, cy - oh); c.lineTo(cx + di, cy - ih); c.stroke()
    c.beginPath(); c.moveTo(ox, cy - oh); c.lineTo(cx + di, cy - ih); c.stroke()
    arrow(c, cx + di, cy, cx + di, cy - ih, VIOLET, 4)
  },
  circuit(c, w, h, t) {
    const l = w * 0.18
    const r = w * 0.82
    const top = h * 0.24
    const bot = h * 0.78
    c.strokeStyle = INK; c.lineWidth = 3; c.lineJoin = 'round'
    c.strokeRect(l, top, r - l, bot - top)
    c.fillStyle = '#fff'; c.fillRect(w / 2 - 44, top - 14, 88, 28)
    c.strokeRect(w / 2 - 44, top - 14, 88, 28); label(c, 'R', w / 2, top, INK, 16)
    c.fillRect(w / 2 - 14, bot - 26, 28, 52)
    c.beginPath(); c.moveTo(w / 2 - 9, bot - 24); c.lineTo(w / 2 - 9, bot + 24); c.stroke()
    c.lineWidth = 6
    c.beginPath(); c.moveTo(w / 2 + 9, bot - 12); c.lineTo(w / 2 + 9, bot + 12); c.stroke()
    label(c, '+', w / 2 - 24, bot - 30, ORANGE, 16); label(c, '−', w / 2 + 26, bot - 30, BLUE, 16)
    const per = 2 * (r - l + bot - top)
    for (let i = 0; i < 12; i++) {
      // Charges run round the loop; the current is shown from + to −.
      let s = (i / 12 + t * 0.09) % 1 * per
      let x
      let y
      if (s < r - l) { x = l + s; y = top } else if ((s -= r - l) < bot - top) { x = r; y = top + s }
      else if ((s -= bot - top) < r - l) { x = r - s; y = bot } else { x = l; y = bot - (s - (r - l)) }
      if (Math.abs(x - w / 2) > 50 || (y !== top && y !== bot)) dot(c, x, y, 5, ORANGE)
    }
    label(c, 'I = U / R', w / 2, (top + bot) / 2, INK, 20)
  },
  atom(c, w, h, t) {
    const cx = w / 2
    const cy = h / 2
    const R = Math.min(w, h) * 0.4
    ;[0.42, 0.72, 1].forEach((k, shell) => {
      c.strokeStyle = GRID; c.lineWidth = 2
      c.beginPath(); c.arc(cx, cy, R * k, 0, Math.PI * 2); c.stroke()
      const count = [2, 4, 3][shell]
      for (let i = 0; i < count; i++) {
        const a = t * (1.5 - shell * 0.4) + (i * Math.PI * 2) / count
        dot(c, cx + R * k * Math.cos(a), cy + R * k * Math.sin(a), 7, BLUE)
      }
    })
    dot(c, cx, cy, R * 0.17, ORANGE)
    label(c, '+', cx, cy, '#fff', 20)
  },
  molecules(c, w, h, t) {
    c.strokeStyle = AXIS; c.lineWidth = 3
    c.strokeRect(w * 0.12, h * 0.12, w * 0.76, h * 0.76)
    const bw = w * 0.76 - 20
    const bh = h * 0.76 - 20
    const tri = (v, span) => Math.abs(((v % (2 * span)) + 2 * span) % (2 * span) - span)
    for (let i = 0; i < 26; i++) {
      const sx = 40 + ((i * 53) % 70)
      const sy = 35 + ((i * 31) % 60)
      const x = w * 0.12 + 10 + tri(i * 97 + t * sx, bw)
      const y = h * 0.12 + 10 + tri(i * 61 + t * sy, bh)
      dot(c, x, y, 7, i % 3 ? BLUE : ORANGE)
    }
  },
  unitcircle(c, w, h, t) {
    const r = Math.min(w * 0.3, h * 0.38)
    const cx = w * 0.36
    const cy = h / 2
    const a = t * 0.7
    c.strokeStyle = AXIS; c.lineWidth = 1.5
    c.beginPath(); c.moveTo(cx - r - 22, cy); c.lineTo(cx + r + 22, cy)
    c.moveTo(cx, cy - r - 22); c.lineTo(cx, cy + r + 22); c.stroke()
    c.strokeStyle = GRID; c.lineWidth = 3
    c.beginPath(); c.arc(cx, cy, r, 0, Math.PI * 2); c.stroke()
    const x = cx + r * Math.cos(a)
    const y = cy - r * Math.sin(a)
    c.lineWidth = 4
    c.strokeStyle = BLUE; c.beginPath(); c.moveTo(cx, cy); c.lineTo(x, cy); c.stroke()
    c.strokeStyle = ORANGE; c.beginPath(); c.moveTo(x, cy); c.lineTo(x, y); c.stroke()
    c.strokeStyle = INK; c.lineWidth = 2.5; c.beginPath(); c.moveTo(cx, cy); c.lineTo(x, y); c.stroke()
    dot(c, x, y, 8, INK)
    const deg = Math.round((((a % (2 * Math.PI)) * 180) / Math.PI))
    label(c, `α = ${deg}°`, w * 0.8, h * 0.3, INK, 18)
    label(c, `cos α = ${fmt(Math.round(Math.cos(a) * 100) / 100)}`, w * 0.8, h * 0.46, BLUE, 17)
    label(c, `sin α = ${fmt(Math.round(Math.sin(a) * 100) / 100)}`, w * 0.8, h * 0.6, ORANGE, 17)
  },
  triangle(c, w, h, t) {
    const k = 0.5 + (Math.sin(t * 0.8) + 1) * 0.25
    const ax = w * 0.18
    const ay = h * 0.8
    const bx = w * 0.78
    const cyy = ay - h * 0.62 * k
    c.fillStyle = 'rgb(37 99 235 / 0.12)'; c.strokeStyle = INK; c.lineWidth = 3; c.lineJoin = 'round'
    c.beginPath(); c.moveTo(ax, ay); c.lineTo(bx, ay); c.lineTo(bx, cyy); c.closePath(); c.fill(); c.stroke()
    c.strokeRect(bx - 18, ay - 18, 18, 18)
    const a = bx - ax
    const b = ay - cyy
    const unit = (w * 0.6) / 4
    label(c, `a = ${fmt(Math.round((a / unit) * 10) / 10)}`, (ax + bx) / 2, ay + 18, BLUE, 16)
    label(c, `b = ${fmt(Math.round((b / unit) * 10) / 10)}`, bx + 44, (ay + cyy) / 2, GREEN, 16)
    label(c, `c = ${fmt(Math.round((Math.hypot(a, b) / unit) * 10) / 10)}`, (ax + bx) / 2 - 30, (ay + cyy) / 2 - 16, ORANGE, 16)
    label(c, 'a² + b² = c²', w * 0.3, h * 0.14, INK, 18)
  },
}

/** Draw one frame of a visual into a w×h canvas context at time t (seconds). */
export function drawVisual(c, w, h, t, visual) {
  c.clearRect(0, 0, w, h)
  try {
    if (visual.type === 'plot') plot(c, w, h, t, visual)
    else if (visual.type === 'surface') surface(c, w, h, t, visual)
    else if (visual.type === 'numberline') numberline(c, w, h, t, visual)
    else if (visual.type === 'chart') chart(c, w, h, t, visual)
    else if (visual.type === 'scene') SCENES[visual.name]?.(c, w, h, t)
  } catch {
    // A formula the parser cannot read leaves the picture empty rather than breaking the slide.
  }
}
