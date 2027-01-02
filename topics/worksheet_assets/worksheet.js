"use strict";
const MATH = { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], throwOnError: false };
const COL = { main: "#1f77b4", red: "#d62728", green: "#2ca02c", orange: "#e07b00", gray: "#7a8794", grid: "#e6ebf0" };
const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

function startMath() {
  if (window.renderMathInElement) renderMathInElement(document.body, MATH);
  else document.getElementById("offline").hidden = false;
}

// ---------------------------------------------------------------- 答え合わせ
const firstTry = new Map();
$$(".q").forEach((q, i) => {
  const ok = q.dataset.ok;
  $$(".ch", q).forEach(b => b.addEventListener("click", () => {
    const good = b.dataset.k === ok;
    if (!firstTry.has(i)) firstTry.set(i, good);
    $$(".ch", q).forEach(c => { c.classList.remove("ok", "ng"); c.setAttribute("aria-pressed", c === b); });
    b.classList.add(good ? "ok" : "ng");
    q.querySelector(".right").hidden = !good;
    $$(".why", q).forEach(w => { w.hidden = good || w.dataset.k !== b.dataset.k; });
    const right = [...firstTry.values()].filter(Boolean).length;
    document.getElementById("score").textContent = `${$$(".q").length}問中 ${firstTry.size}問に解答, 1回目で正解 ${right}問`;
  }));
  const hb = q.querySelector(".hb"), sb = q.querySelector(".sb"), sol = q.querySelector(".sol");
  if (hb) hb.addEventListener("click", () => {
    const rest = $$(".hint[hidden]", q);
    if (rest.length) rest[0].hidden = false;
    if (rest.length <= 1) hb.disabled = true; else hb.textContent = "次のヒントを見る";
  });
  sb.addEventListener("click", () => { sol.hidden = !sol.hidden; sb.textContent = sol.hidden ? "解答を見る" : "解答を閉じる"; });
});
document.getElementById("print").addEventListener("click", () => window.print());

// ---------------------------------------------------------------- グラフ
function compile(expr, names = ["x"]) {
  return new Function(...names, `const {sqrt,sin,cos,tan,asin,acos,atan,log,exp,PI}=Math, Abs=Math.abs; return ${expr};`);
}
const num = (v, d = 4) => !Number.isFinite(v) ? "なし" : (Object.is(v, -0) || Math.abs(v) < 0.5 * 10 ** -d ? 0 : v).toFixed(d).replace(/(\.\d*?)0+$/, "$1").replace(/\.$/, "").replace("-", "−");
const piText = v => `${num(v, 2)} (${num(v * 180 / Math.PI, 0)}°)`;

function niceStep(span, count) {
  const raw = span / count, p = 10 ** Math.floor(Math.log10(raw)), m = raw / p;
  return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
}

// 値の分布から縦の範囲を決める(漸近線のある関数では, 大きすぎる値を切る)
function autoY(fs, x0, x1, must = []) {
  const ys = [];
  for (const f of fs) for (let i = 0; i <= 400; i++) { const y = f(x0 + (x1 - x0) * i / 400); if (Number.isFinite(y)) ys.push(y); }
  ys.sort((a, b) => a - b);
  const pts = must.filter(Number.isFinite);
  let lo = Math.min(ys[Math.floor(ys.length * 0.04)] ?? -1, ...pts), hi = Math.max(ys[Math.ceil(ys.length * 0.96) - 1] ?? 1, ...pts);
  if (hi - lo < 1e-6) { lo -= 1; hi += 1; }
  const pad = (hi - lo) * 0.18;
  return [lo - pad, hi + pad];
}

class Plot {
  constructor(host, view, { equal = false, pi = false, square = false } = {}) {
    this.host = host; this.square = square; this.home = view.slice(); this.view = view.slice(); this.equal = equal; this.pi = pi; this.draw = () => {};
    this.cv = document.createElement("canvas");
    this.cv.setAttribute("role", "img"); this.cv.setAttribute("aria-label", "グラフ");
    host.append(this.cv);
    this.cx = this.cv.getContext("2d");
    new ResizeObserver(() => this.render()).observe(this.cv);
    if (!equal) {
      let drag = null;
      this.cv.addEventListener("pointerdown", e => { drag = [e.clientX, e.clientY, this.v.slice()]; this.cv.setPointerCapture(e.pointerId); });
      this.cv.addEventListener("pointermove", e => {
        if (!drag) return;
        const [a, b, c, d] = drag[2], dx = (e.clientX - drag[0]) / this.w * (b - a), dy = (e.clientY - drag[1]) / this.h * (d - c);
        this.view = [a - dx, b - dx, c + dy, d + dy]; this.render();
      });
      for (const ev of ["pointerup", "pointercancel"]) this.cv.addEventListener(ev, () => { drag = null; });
      const row = document.createElement("div"); row.className = "row";
      for (const [name, fn] of [["拡大", () => this.zoom(0.7)], ["縮小", () => this.zoom(1 / 0.7)], ["もとの範囲", () => { this.view = this.home.slice(); this.render(); }]]) {
        const b = document.createElement("button"); b.type = "button"; b.textContent = name; b.onclick = fn; row.append(b);
      }
      host.append(row);
    }
  }
  zoom(k) {
    const [a, b, c, d] = this.view, mx = (a + b) / 2, my = (c + d) / 2;
    this.view = [mx - (mx - a) * k, mx + (b - mx) * k, my - (my - c) * k, my + (d - my) * k]; this.render();
  }
  setHome(v) { this.home = v.slice(); this.view = v.slice(); this.render(); }
  X(x) { return (x - this.v[0]) / (this.v[1] - this.v[0]) * this.w; }
  Y(y) { return (this.v[3] - y) / (this.v[3] - this.v[2]) * this.h; }
  render() {
    const r = this.cv.getBoundingClientRect();
    if (!r.width) return;
    const k = window.devicePixelRatio || 1;
    this.w = r.width; this.h = r.height;
    this.cv.width = Math.round(r.width * k); this.cv.height = Math.round(r.height * k);
    this.v = this.view.slice();
    if (this.equal) { const half = (this.v[3] - this.v[2]) / 2 * this.w / this.h; this.v[0] = -half; this.v[1] = half; }
    if (this.square) { const m = (this.v[2] + this.v[3]) / 2, half = (this.v[1] - this.v[0]) / 2 * this.h / this.w; this.v[2] = m - half; this.v[3] = m + half; }   // 縦と横の目盛りの幅をそろえる
    const c = this.cx; c.setTransform(k, 0, 0, k, 0, 0); c.clearRect(0, 0, this.w, this.h);
    this.axes(); this.draw(this);
  }
  axes() {
    const c = this.cx, [a, b, lo, hi] = this.v;
    c.font = "12px sans-serif"; c.lineWidth = 1;
    const sx = this.pi && b - a < 30 ? (b - a > 7 ? Math.PI / 1 : Math.PI / 2) : niceStep(b - a, Math.max(4, this.w / 90)), sy = niceStep(hi - lo, 6);
    const ax = Math.min(Math.max(this.Y(0), 0), this.h), ay = Math.min(Math.max(this.X(0), 0), this.w);
    const line = (x0, y0, x1, y1, col) => { c.strokeStyle = col; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); };
    c.fillStyle = COL.gray;
    for (let i = Math.ceil(a / sx); i * sx <= b; i++) {
      line(this.X(i * sx), 0, this.X(i * sx), this.h, COL.grid);
      if (i === 0) continue;
      let t = num(i * sx, 6);
      if (this.pi && b - a < 30) { const h = Math.round(i * sx / (Math.PI / 2)), s = h < 0 ? "−" : "", m = Math.abs(h); t = m % 2 ? `${s}${m === 1 ? "" : m}π/2` : `${s}${m === 2 ? "" : m / 2}π`; }
      const px = this.X(i * sx), half = c.measureText(t).width / 2;
      if (px < half + 2 || px > this.w - half - 2) continue;
      c.textAlign = "center"; c.fillText(t, px, Math.min(ax + 14, this.h - 4));
    }
    for (let i = Math.ceil(lo / sy); i * sy <= hi; i++) {
      line(0, this.Y(i * sy), this.w, this.Y(i * sy), COL.grid);
      if (i === 0) continue;
      const right = ay > 40; c.textAlign = right ? "right" : "left";
      if (this.Y(i * sy) < 8 || this.Y(i * sy) > this.h - 8) continue;
      c.fillText(num(i * sy, 6), ay + (right ? -5 : 5), this.Y(i * sy) + 4);
    }
    if (lo <= 0 && hi >= 0) line(0, ax, this.w, ax, "#4a5763");
    if (a <= 0 && b >= 0) line(ay, 0, ay, this.h, "#4a5763");
  }
  curve(f, col = COL.main, { width = 2.5, dash = [], from = -Infinity, to = Infinity } = {}) {
    const c = this.cx, [a, b, lo, hi] = this.v, n = Math.round(this.w * 2), H = hi - lo;
    c.save(); c.strokeStyle = col; c.lineWidth = width; c.setLineDash(dash); c.beginPath();
    let prev = null;
    for (let i = 0; i <= n; i++) {
      const x = a + (b - a) * i / n, y = x < from || x > to ? NaN : f(x);
      if (!Number.isFinite(y)) { prev = null; continue; }
      const yy = Math.max(lo - 3 * H, Math.min(hi + 3 * H, y));
      // 漸近線や, とびのあるところでは線をつながない
      const jump = prev !== null && (Math.abs(yy - prev) > H || Math.abs(y - prev) > 0.02 * H && Math.abs(f(x - (b - a) / n * 0.5) - (y + prev) / 2) > 0.45 * Math.abs(y - prev));
      if (prev === null || jump) c.moveTo(this.X(x), this.Y(yy)); else c.lineTo(this.X(x), this.Y(yy));
      prev = yy;
    }
    c.stroke(); c.restore();
  }
  seg(x0, y0, x1, y1, col, width = 1.5, dash = []) {
    const c = this.cx; c.save(); c.strokeStyle = col; c.lineWidth = width; c.setLineDash(dash);
    c.beginPath(); c.moveTo(this.X(x0), this.Y(y0)); c.lineTo(this.X(x1), this.Y(y1)); c.stroke(); c.restore();
  }
  fill(f, a, b) {                       // 曲線と x 軸の間。上側は緑, 下側は赤
    const c = this.cx, n = 400, o = this.Y(0);
    c.save();
    for (const [s, col] of [[1, "rgba(44,160,44,.28)"], [-1, "rgba(214,39,40,.25)"]]) {
      c.fillStyle = col; c.beginPath(); c.moveTo(this.X(a), o);
      for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n, y = f(x); c.lineTo(this.X(x), Number.isFinite(y) && y * s > 0 ? this.Y(y) : o); }
      c.lineTo(this.X(b), o); c.closePath(); c.fill();
    }
    c.restore();
  }
  band(f, g, a, b) {                    // 2つの曲線の間。f が上なら緑, g が上なら赤
    const c = this.cx, n = 400, P = [];
    for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n, u = f(x), v = g(x); if (Number.isFinite(u) && Number.isFinite(v)) P.push([x, u, v]); }
    c.save();
    for (const [s, col] of [[1, "rgba(44,160,44,.28)"], [-1, "rgba(214,39,40,.25)"]]) {
      c.fillStyle = col; c.beginPath();
      P.forEach(([x, u, v], i) => c[i ? "lineTo" : "moveTo"](this.X(x), this.Y(s * (u - v) > 0 ? u : v)));
      for (const [x, , v] of P.slice().reverse()) c.lineTo(this.X(x), this.Y(v));
      c.closePath(); c.fill();
    }
    c.restore();
  }
  oval(x, r, col) {                     // 横から見た切り口の円
    if (!Number.isFinite(r)) return;
    const c = this.cx, h = Math.abs(this.Y(0) - this.Y(r));
    c.save(); c.strokeStyle = col; c.lineWidth = 2.5; c.beginPath(); c.ellipse(this.X(x), this.Y(0), h * 0.18, h, 0, 0, 7); c.stroke(); c.restore();
  }
  rect(x0, x1, y, edge = true) {
    const c = this.cx, p = this.X(x0), q = this.X(x1), o = this.Y(0), r = this.Y(y);
    c.save(); c.fillStyle = y < 0 ? "rgba(214,39,40,.25)" : "rgba(44,160,44,.28)"; c.fillRect(p, Math.min(o, r), q - p, Math.abs(o - r));
    if (edge) { c.strokeStyle = y < 0 ? COL.red : COL.green; c.lineWidth = 1; c.strokeRect(p, Math.min(o, r), q - p, Math.abs(o - r)); }
    c.restore();
  }
  dot(x, y, col, open = false) {
    if (!Number.isFinite(y)) return;
    const c = this.cx; c.beginPath(); c.arc(this.X(x), this.Y(y), 6, 0, 7); c.fillStyle = open ? "#fff" : col; c.fill();
    c.lineWidth = 2; c.strokeStyle = col; c.stroke();
  }
}

function slider(host, { label, min, max, step, value, show, on }) {
  const l = document.createElement("label"), s = document.createElement("span"), r = document.createElement("input");
  Object.assign(r, { type: "range", min, max, step }); r.value = value;
  const put = () => { s.textContent = `${label} = ${show(+r.value)}`; };
  r.addEventListener("input", () => { put(); on(+r.value); });
  put(); l.append(s, r); host.append(l);
  return { get: () => +r.value };
}
function part(host, cls) { const d = document.createElement("div"); d.className = cls; host.append(d); return d; }

const KINDS = {
  near(host, g) {
    const f = compile(g.e), H = [1, 0.5, 0.2, 0.1, 0.05, 0.01, 0.001].filter(v => v <= (g.w || 4) / 2 && v >= (g.eps || 0));   // 図に入る距離だけ
    let h = H[0];
    const lim = s => f(g.a + s * (g.eps || 1e-5));
    const R = g.w || 4, view = [g.a - R, g.a + R, ...autoY([f], g.a - R / 2, g.a + R / 2, [lim(1), lim(-1)])];
    const row = part(host, "row"), plot = new Plot(host, view, { pi: g.pi }), out = part(host, "out");
    const upd = () => {
      out.textContent = [[-1, "左"], [1, "右"]].filter(([s]) => !g.side || s === g.side)
        .map(([s, n]) => `${n}: x = ${num(g.a + s * h)} のとき ${num(f(g.a + s * h), 5)}`).join("　");
      plot.render();
    };
    slider(row, { label: `${num(g.a)} からの距離`, min: 0, max: H.length - 1, step: 1, value: 0, show: i => H[i], on: i => { h = H[i]; upd(); } });
    plot.draw = p => {
      p.curve(x => Math.abs(x - g.a) < 1e-9 ? NaN : Math.abs(x - g.a) < (g.eps || 0) ? lim(1) : f(x));
      for (const s of [-1, 1]) p.dot(g.a, lim(s), COL.main, true);
      if (g.side !== 1) p.dot(g.a - h, f(g.a - h), COL.green);
      if (g.side !== -1) p.dot(g.a + h, f(g.a + h), COL.red);
    };
    upd();
  },
  far(host, g) {
    const f = compile(g.e), s = g.sign, E = [5, 10, 20, 50, 100, 500, 1000, 10000].filter(v => v <= (g.M || 10000) && (v > 5 || g.M <= 20));
    let M = E[0];
    const L = g.inf ? NaN : f(s * (g.M || 1e6));      // 発散するときは, 端の値を図の範囲に入れない
    const range = () => { const near = [s * M / 10, s * M].sort((a, b) => a - b); const y = autoY([f], ...near, [L, 0]); return s > 0 ? [-0.08 * M, M * 1.05, ...y] : [-M * 1.05, 0.08 * M, ...y]; };
    const row = part(host, "row"), plot = new Plot(host, range()), out = part(host, "out");
    const upd = () => { out.textContent = `x = ${num(s * M, 0)} のとき ${num(f(s * M), 5)}`; plot.setHome(range()); };
    slider(row, { label: "x の端", min: 0, max: E.length - 1, step: 1, value: 0, show: i => num(s * E[i], 0), on: i => { M = E[i]; upd(); } });
    plot.draw = p => { p.curve(f); p.dot(s * M, f(s * M), COL.red); };
    upd();
  },
  trace(host, g) {
    if (g.note) part(host, "note").textContent = g.note;
    const fs = g.fs.map(([e]) => compile(e)), cols = [COL.main, COL.orange];
    let k = 0, t = g.t;
    const viewOf = i => [...g.x, ...(g.y || autoY(g.overlay ? fs : [fs[i]], ...g.x, [0]))];
    if (g.choose) {
      const row = part(host, "row");
      g.fs.forEach(([, tex], i) => {
        const b = document.createElement("button"); b.type = "button"; b.textContent = `$${tex}$`; if (!i) b.className = "on";
        b.onclick = () => { k = i; $$("button", row).forEach(c => c.classList.toggle("on", c === b)); plot.setHome(viewOf(i)); upd(); };
        row.append(b);
      });
      if (window.renderMathInElement) renderMathInElement(row, MATH);
    }
    const row = part(host, "row"), plot = new Plot(host, viewOf(0), { pi: g.pi }), out = part(host, "out");
    const upd = () => {
      const f = fs[k];
      const [n1, n2] = g.names || ["もとの式", "正解の式"];
      out.textContent = g.overlay ? `青(太線, ${n1}): ${num(fs[0](t))}　橙(破線, ${n2}): ${num(fs[1](t))}`
        : g.sym ? `f(${num(t, 2)}) = ${num(f(t))}　f(${num(-t, 2)}) = ${num(f(-t))}` : `${g.var || "x"} = ${num(t, 2)} のとき ${num(f(t))}`;
      plot.render();
    };
    const [lo, hi] = g.dom || (g.sym ? [0, g.x[1]] : g.x);
    const sl = slider(row, { label: g.var || "x", min: lo, max: hi, step: hi - lo >= 4 ? 0.05 : (hi - lo) / 200, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      if (g.overlay) { p.curve(fs[0], COL.main, { width: 6 }); p.curve(fs[1], COL.orange, { dash: [7, 5] }); p.dot(t, fs[0](t), COL.red); return; }
      const f = fs[k];
      if (g.dom) { p.curve(f, COL.gray, { width: 1.5, dash: [4, 4] }); p.curve(f, COL.main, { width: 4, from: g.dom[0], to: g.dom[1] }); p.seg(0, f(t), t, f(t), COL.red, 1.5, [4, 4]); }
      else p.curve(f, cols[0]);
      if (g.sym) p.dot(-t, f(-t), COL.green);
      p.dot(t, f(t), COL.red);
    };
    t = sl.get();                                 // 目盛りに丸めた値にそろえる
    upd();
  },
  secant(host, g) {
    const f = compile(g.e), m = g.m || 1, n = g.n || 0, r = g.r || 1, a = g.a, fa = f(a);
    let h = g.h;
    const R = Math.max(2.5, Math.abs(g.h) * 1.3);
    if (g.note) part(host, "note").textContent = g.note;
    const row = part(host, "row"), plot = new Plot(host, [a - R, a + R, ...autoY([f], a - R, a + R, [fa])]), out = part(host, "out");
    const pts = () => [a + m * h, a - n * h], quot = () => (f(pts()[0]) - f(pts()[1])) / (r * h);
    const upd = () => { out.textContent = `h = ${num(h, 3)} のとき, ${g.m ? "式の値" : "2点を通る直線の傾き"}は ${num(quot())}　接線の傾きは ${num(g.slope)}`; plot.render(); };
    // h = 0 をとばして, 0 の近くほど細かく動かす
    const sgn = Math.sign(g.h), H = [5, 4, 3, 2, 1, 0.5, 0.2, 0.1, 0.01, 0.001].filter(v => v <= Math.abs(g.h));
    const V = [...H.map(v => v * sgn), ...H.slice().reverse().map(v => -v * sgn)];
    slider(row, { label: "h", min: 0, max: V.length - 1, step: 1, value: 0, show: i => num(V[i], 3), on: i => { h = V[i]; upd(); } });
    plot.draw = p => {
      p.curve(f);
      const [x1, x0] = pts(), k = (f(x1) - f(x0)) / (x1 - x0), [lo, hi] = p.v;
      p.seg(lo, fa + g.slope * (lo - a), hi, fa + g.slope * (hi - a), COL.orange, 2, [7, 5]);
      if (Number.isFinite(k)) p.seg(lo, f(x0) + k * (lo - x0), hi, f(x0) + k * (hi - x0), COL.green, 2);
      p.dot(a, fa, COL.red); p.dot(x1, f(x1), COL.green); if (n) p.dot(x0, f(x0), COL.green);
    };
    upd();
  },
  deriv(host, g) {
    const f = compile(g.e), d = compile(g.d);
    let t = g.t;
    if (g.note) part(host, "note").textContent = g.note;
    const row = part(host, "row"), plot = new Plot(host, [...g.x, ...(g.y || autoY([f, d], ...g.x, [0]))], { pi: g.pi }), out = part(host, "out");
    const upd = () => { out.textContent = `${g.var || "x"} = ${num(t, 2)} のとき, 青い曲線の接線(緑)の傾きは ${num(d(t))}. 橙の破線(導関数)の高さと等しい.`; plot.render(); };
    const sl = slider(row, { label: g.var || "x", min: Math.round(g.x[0] * 20) / 20, max: g.x[1], step: 0.05, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      p.curve(f); p.curve(d, COL.orange, { width: 2, dash: [7, 5] });
      const y = f(t), k = d(t), w = (p.v[1] - p.v[0]) * 0.16;
      if (Number.isFinite(y) && Number.isFinite(k)) p.seg(t - w, y - k * w, t + w, y + k * w, COL.green, 2.5);
      p.seg(t, y, t, k, COL.gray, 1, [3, 3]); p.dot(t, y, COL.red); p.dot(t, k, COL.orange);
    };
    t = sl.get(); upd();
  },
  pcurve(host, g) {
    const f = compile(g.fx, ["t"]), q = compile(g.fy, ["t"]), [lo, hi] = g.t, h = (hi - lo) * 1e-5, D = (F, t) => (F(t + h) - F(t - h)) / (2 * h);
    let t = g.t0, a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
    for (let i = 0; i <= 600; i++) { const s = lo + (hi - lo) * i / 600, x = f(s), y = q(s); a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); }
    const R = (g.vec ? 1.5 : 1) * Math.max((b - a) * 0.6, (d - c) * 1.45), mx = (a + b) / 2, my = (c + d) / 2;      // 縦と横の目盛りの幅をそろえて全体が入る範囲
    const row = part(host, "row"), plot = new Plot(host, [mx - R, mx + R, my - R / 2, my + R / 2], { square: true }), out = part(host, "out");
    const upd = () => {
      const u = D(f, t), v = D(q, t), z = 1e-4 * (Math.abs(u) + Math.abs(v)) + 1e-6;
      out.textContent = `t = ${num(t, 2)} のとき (x, y) = (${num(f(t), 3)}, ${num(q(t), 3)}), dx/dt = ${num(u, 3)}, dy/dt = ${num(v, 3)}, ` + (g.vec ? `速さ ${num(Math.hypot(u, v), 3)}` : `dy/dx = ${Math.abs(u) < z ? "なし" : num(v / u, 3)}`);
      plot.render();
    };
    const sl = slider(row, { label: "t", min: lo, max: hi, step: hi - lo >= 4 ? 0.05 : 0.01, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      const X = p.cx; X.strokeStyle = COL.main; X.lineWidth = 2.5; X.beginPath();
      for (let i = 0; i <= 800; i++) { const s = lo + (hi - lo) * i / 800; X[i ? "lineTo" : "moveTo"](p.X(f(s)), p.Y(q(s))); }
      X.stroke();
      const x = f(t), y = q(t), u = D(f, t), v = D(q, t), L = Math.hypot(u, v), w = (p.v[1] - p.v[0]) * 0.15;
      if (L > 1e-6) {
        const k = g.vec ? Math.min(1, 1.5 * w / L) : w / L;
        p.seg(g.vec ? x : x - u * k, g.vec ? y : y - v * k, x + u * k, y + v * k, COL.orange, 2.5);
        if (g.vec) for (const s of [0.5, -0.5]) p.seg(x + u * k, y + v * k, x + u * k - (u - s * v) / L * w * 0.25, y + v * k - (v + s * u) / L * w * 0.25, COL.orange, 2.5);
      }
      p.dot(x, y, COL.red);
    };
    t = sl.get(); upd();
  },
  mvt(host, g) {
    const f = compile(g.e), { a, b } = g, h = (b - a) * 1e-5, d = x => (f(x + h) - f(x - h)) / (2 * h), m = (f(b) - f(a)) / (b - a);
    let t = a + (b - a) * 0.15;
    part(host, "note").textContent = "接点を動かして, 灰色の直線 AB に平行な接線をさがそう.";
    const row = part(host, "row"), plot = new Plot(host, [...g.x, ...autoY([f], ...g.x, [f(a), f(b)])]), out = part(host, "out");
    const upd = () => { out.textContent = `直線 AB の傾き ${num(m, 3)}　x = ${num(t, 3)} での接線の傾き ${num(d(t), 3)}`; plot.render(); };
    const sl = slider(row, { label: "x", min: a + (b - a) / 200, max: b - (b - a) / 200, step: (b - a) / 200, value: t, show: v => num(v, 3), on: v => { t = v; upd(); } });
    plot.draw = p => {
      p.curve(f); p.seg(a, f(a), b, f(b), COL.gray, 2, [6, 4]);
      const w = (p.v[1] - p.v[0]) * 0.2, y = f(t), k = d(t);
      p.seg(t - w, y - k * w, t + w, y + k * w, COL.orange, 2.5);
      p.dot(a, f(a), COL.gray); p.dot(b, f(b), COL.gray); p.dot(t, y, COL.red);
    };
    t = sl.get(); upd();
  },
  area(host, g) {
    const f = compile(g.e), { a, b } = g, st = (b - a) / 200;
    const sum = (t, h) => { const n = 400, d = (t - a) / n; let s = 0; for (let i = 0; i <= n; i++) s += (i % n ? (i % 2 ? 4 : 2) : 1) * h(f(a + i * d)); return s * d / 3; };   // シンプソンの公式
    let t = a + (b - a) * 0.4;
    part(host, "note").textContent = g.note || "上端 t を動かして, 定積分の値を見よう. 緑は x 軸の上側, 赤は下側.";
    const row = part(host, "row"), plot = new Plot(host, [...g.x, ...autoY([f], a, b, [0, f(a), f(b)])]), out = part(host, "out");
    const upd = () => { out.textContent = `${num(a, 2)} から t = ${num(t, 2)} までの定積分: ${num(sum(t, v => v), 3)}` + (g.area ? `　面積: ${num(sum(t, Math.abs), 3)}` : ""); plot.render(); };
    const sl = slider(row, { label: "t", min: a, max: b, step: st, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => { p.fill(f, a, t); p.curve(f); p.seg(t, 0, t, f(t), COL.orange, 2.5); p.dot(t, f(t), COL.orange); };
    t = sl.get(); upd();
  },
  between(host, g) {
    const f = compile(g.e), h = compile(g.e2), { a, b } = g;
    const sum = t => { const n = 600, d = (t - a) / n; let s = 0; for (let i = 0; i < n; i++) s += Math.abs(f(a + (i + 0.5) * d) - h(a + (i + 0.5) * d)); return s * d; };   // 中点の値による近似
    let t = a + (b - a) * 0.4;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "t を動かして, 2つの曲線の間の面積をためよう. 緑は青い曲線が上, 赤は橙の曲線が上の部分.";
    const row = part(host, "row"), plot = new Plot(host, [...g.x, ...autoY([f, h], a, b, [f(a), f(b), h(a), h(b)])]), out = part(host, "out");
    const upd = () => { out.textContent = `x = ${num(a, 2)} から t = ${num(t, 2)} までの面積: ${num(sum(t), 3)}`; plot.render(); };
    const sl = slider(row, { label: "t", min: a, max: b, step: (b - a) / 200, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => { p.band(f, h, a, t); p.curve(f); p.curve(h, COL.orange); p.seg(t, f(t), t, h(t), COL.gray, 3); };
    t = sl.get(); upd();
  },
  polyline(host, g) {
    const f = compile(g.e), { a, b } = g, N = [...new Set([1, 2, 3, 4, 6, 8, 12, 20, 50, g.n])].sort((p, q) => p - q);
    const len = n => { const d = (b - a) / n; let s = 0; for (let i = 0; i < n; i++) s += Math.hypot(d, f(a + (i + 1 === n ? b - a : (i + 1) * d)) - f(a + i * d)); return s; };
    let n = g.n;
    const row = part(host, "row"), m = (b - a) * 0.1, plot = new Plot(host, [a - m, b + m, ...autoY([f], a, b, [f(a), f(b)])]), out = part(host, "out");
    const upd = () => { out.textContent = `線分 ${n} 本の折れ線の長さ: ${num(len(n))}`; plot.render(); };
    slider(row, { label: "線分の数", min: 0, max: N.length - 1, step: 1, value: N.indexOf(n), show: i => N[i], on: i => { n = N[i]; upd(); } });
    plot.draw = p => {
      p.curve(f, COL.main, { width: 4, from: a, to: b });
      const d = (b - a) / n, X = i => i === n ? b : a + i * d;
      for (let i = 0; i < n; i++) p.seg(X(i), f(X(i)), X(i + 1), f(X(i + 1)), COL.orange, 2);
      if (n <= 20) for (let i = 0; i <= n; i++) p.dot(X(i), f(X(i)), COL.orange);
    };
    upd();
  },
  revolve(host, g) {
    const f = compile(g.e), h = g.e2 ? compile(g.e2) : () => 0, { a, b } = g;
    const sum = t => { const n = 1000, d = (t - a) / n; let s = 0; for (let i = 0; i < n; i++) { const x = a + (i + 0.5) * d; s += f(x) ** 2 - h(x) ** 2; } return Math.PI * s * d; };   // 中点の値による近似
    let t = a + (b - a) * 0.5, R = 0;
    for (let i = 0; i <= 200; i++) { const y = Math.abs(f(a + (b - a) * i / 200)); if (Number.isFinite(y)) R = Math.max(R, y); }
    part(host, "note").textContent = "回転体を横から見た図. t を動かして, 切り口(橙)の面積と, そこまでの体積を見よう.";
    const row = part(host, "row"), m = (b - a) * 0.15, plot = new Plot(host, [a - m, b + m, -R * 1.15, R * 1.15]), out = part(host, "out");
    const upd = () => { out.textContent = `t = ${num(t, 2)} での切り口の面積: ${num(Math.PI * (f(t) ** 2 - h(t) ** 2), 3)}　x = ${num(a, 2)} から t までの体積: ${num(sum(t), 3)}`; plot.render(); };
    const sl = slider(row, { label: "t", min: a, max: b, step: (b - a) / 200, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      const o = { from: a, to: b };
      p.band(f, h, a, t); p.band(x => -h(x), x => -f(x), a, t);
      p.curve(f, COL.main, o); p.curve(x => -f(x), COL.main, { ...o, dash: [6, 4] });
      if (g.e2) { p.curve(h, COL.red, o); p.curve(x => -h(x), COL.red, { ...o, dash: [6, 4] }); }
      p.oval(t, f(t), COL.orange); if (g.e2) p.oval(t, h(t), COL.red);
    };
    t = sl.get(); upd();
  },
  polar(host, g) {
    const f = compile(g.e, ["t"]), { a, b } = g, h = (b - a) * 1e-6, d = t => (f(t + h) - f(t - h)) / (2 * h);
    const sum = (F, t) => { const n = 1000, k = (t - a) / n; let s = 0; for (let i = 0; i < n; i++) s += F(a + (i + 0.5) * k); return s * k; };   // 中点の値による近似
    let t = a + (b - a) * 0.4, x0 = 0, x1 = 0, y0 = 0, y1 = 0;
    for (let i = 0; i <= 800; i++) { const s = a + (b - a) * i / 800, r = f(s), x = r * Math.cos(s), y = r * Math.sin(s); x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    const R = Math.max((x1 - x0) * 0.6, (y1 - y0) * 1.25), mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
    part(host, "note").textContent = "θ を動かして, 動径(橙)が通った部分の面積と, 曲線の長さを見よう.";
    const row = part(host, "row"), plot = new Plot(host, [mx - R, mx + R, my - R / 2, my + R / 2], { square: true }), out = part(host, "out");
    const upd = () => { out.textContent = `θ = ${piText(t)} のとき r = ${num(f(t), 3)}　ここまでの面積: ${num(sum(s => f(s) ** 2 / 2, t), 3)}　長さ: ${num(sum(s => Math.hypot(f(s), d(s)), t), 3)}`; plot.render(); };
    const sl = slider(row, { label: "θ", min: a, max: b, step: (b - a) / 200, value: t, show: piText, on: v => { t = v; upd(); } });
    plot.draw = p => {
      const c = p.cx, path = (u, v) => { for (let i = 0; i <= 800; i++) { const s = u + (v - u) * i / 800, r = f(s); c[i ? "lineTo" : "moveTo"](p.X(r * Math.cos(s)), p.Y(r * Math.sin(s))); } };
      c.save(); c.fillStyle = "rgba(44,160,44,.28)"; c.beginPath(); path(a, t); c.lineTo(p.X(0), p.Y(0)); c.closePath(); c.fill();
      c.strokeStyle = COL.main; c.lineWidth = 2.5; c.beginPath(); path(a, b); c.stroke(); c.restore();
      const r = f(t); p.seg(0, 0, r * Math.cos(t), r * Math.sin(t), COL.orange, 2.5); p.dot(r * Math.cos(t), r * Math.sin(t), COL.red);
    };
    t = sl.get(); upd();
  },
  ppoint(host, g) {
    const R = Math.ceil(g.r * 1.3), st = 0.05;
    let r = R / 2, d = 15;
    part(host, "note").textContent = "r と θ を動かして, 赤い丸の点に合わせよう.";
    const row = part(host, "row"), plot = new Plot(host, [-2 * R, 2 * R, -R, R], { square: true }), out = part(host, "out"), th = () => d * Math.PI / 180;
    const upd = () => { out.textContent = `極座標 (r, θ) = (${num(r, 2)}, ${d}°)　直交座標 (x, y) = (${num(r * Math.cos(th()), 3)}, ${num(r * Math.sin(th()), 3)})`; plot.render(); };
    const a = slider(row, { label: "r", min: 0, max: R, step: st, value: r, show: v => num(v, 2), on: v => { r = v; upd(); } });
    slider(row, { label: "θ", min: 0, max: 345, step: 15, value: d, show: v => `${v}°`, on: v => { d = v; upd(); } });
    plot.draw = p => {
      const c = p.cx; c.save(); c.strokeStyle = COL.gray; c.setLineDash([4, 4]); c.beginPath(); c.arc(p.X(0), p.Y(0), Math.abs(p.X(r) - p.X(0)), 0, 7); c.stroke(); c.restore();
      const x = r * Math.cos(th()), y = r * Math.sin(th());
      p.seg(0, 0, x, y, COL.orange, 3); p.dot(x, y, COL.orange); p.dot(g.r * Math.cos(g.th), g.r * Math.sin(g.th), COL.red, true);
    };
    r = a.get(); upd();
  },
  impr(host, g) {
    const f = compile(g.e), F = compile(g.F), inf = g.side === "inf", w = g.b - g.a;
    const S = inf ? [1, 2, 5, 10, 100, 1000, 10000].map(v => g.a + v * Math.max(1, Math.abs(g.a))) : [0.5, 0.2, 0.1, 0.01, 0.001, 0.0001, 0.000001].map(v => g.side === "a" ? g.a + v * w : g.b - v * w);
    let k = 1;
    const rng = () => g.side === "a" ? [S[k], g.b] : [g.sym ? -S[k] : g.a, S[k]];
    part(host, "note").textContent = (g.note || "") + (inf ? "端 b を大きくして, 定積分の値がどうなるか見よう." : "端を, 定義されない点に近づけて, 定積分の値がどうなるか見よう.");
    const row = part(host, "row"), plot = new Plot(host, g.view), out = part(host, "out");
    const upd = () => { const [u, v] = rng(); out.textContent = `${num(u, 6)} から ${num(v, 6)} までの定積分: ${num(F(v) - F(u), 5)}`; plot.render(); };
    slider(row, { label: inf ? "b" : "端", min: 0, max: S.length - 1, step: 1, value: k, show: i => num(S[i], 6), on: i => { k = i; upd(); } });
    plot.draw = p => { const [u, v] = rng(), lo = Math.max(u, p.v[0]), hi = Math.min(v, p.v[1]); if (hi > lo) p.fill(f, lo, hi); p.curve(f); };
    upd();
  },
  taylor(host, g) {
    const f = compile(g.e), c = g.c, P = (x, n) => { let s = 0; for (let k = n; k >= 0; k--) s = s * (x - g.a) + c[k]; return s; };
    let n = Math.min(1, c.length - 1);
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "次数 n を上げて, 近似式(橙)がもとの関数(青)に近づく様子を見よう." + (g.R ? " 点線は収束する範囲の端." : "");
    const Y = autoY([f], ...g.x, [f(g.a)]), row = part(host, "row"), plot = new Plot(host, [...g.x, ...Y]), out = part(host, "out");
    const upd = () => { const t = g.a + 0.3 * (g.x[1] - g.a); out.textContent = `${n} 次までの式.　x = ${num(t, 2)} での値: 近似式 ${num(P(t, n), 5)}, もとの関数 ${num(f(t), 5)}`; plot.render(); };
    slider(row, { label: "次数 n", min: 0, max: c.length - 1, step: 1, value: n, show: v => v, on: v => { n = v; upd(); } });
    plot.draw = p => {
      if (g.R) for (const s of [-1, 1]) p.seg(g.a + s * g.R, p.v[2], g.a + s * g.R, p.v[3], COL.gray, 1.5, [4, 4]);
      p.curve(f, COL.main, { width: 4 }); p.curve(x => P(x, n), COL.orange); p.dot(g.a, f(g.a), COL.red);
    };
    upd();
  },
  seq(host, g) {
    const f = compile(g.e, ["n"]), M = g.N || 60, A = Array.from({ length: M }, (_, i) => f(i + 1)), S = []; A.reduce((s, v, i) => S[i] = s + v, 0);
    const top = Math.min(M, 20);
    let N = Math.min(8, top);
    part(host, "note").textContent = g.sum ? "項の数を増やして, 部分和(赤)がどうなるか見よう. 緑は各項の値." : "n を大きくして, 数列の値がどうなるか見よう.";
    const B = g.sum ? S : A, vals = n => [...B.slice(0, n), ...(g.sum ? A.slice(0, n) : []), 0, ...(g.L === undefined ? [] : [g.L])];
    const view = () => { const v = vals(N), lo = Math.min(...v), hi = Math.max(...v), d = (hi - lo || 1) * 0.15; return [-0.05 * N, N + 1, lo - d, hi + d]; };
    const row = part(host, "row"), plot = new Plot(host, view()), out = part(host, "out");
    const upd = () => { out.textContent = `n = ${N} のとき ${g.sum ? `項 ${num(A[N - 1], 5)}, 部分和 ${num(S[N - 1], 5)}` : num(A[N - 1], 5)}`; plot.setHome(view()); };
    slider(row, { label: "n", min: 1, max: M, step: 1, value: N, show: v => v, on: v => { N = v; upd(); } });
    plot.draw = p => {
      if (g.L !== undefined) p.seg(p.v[0], g.L, p.v[1], g.L, COL.orange, 2, [6, 4]);
      for (let i = 0; i < N; i++) { if (g.sum) p.seg(i + 1, 0, i + 1, A[i], COL.green, 3); p.dot(i + 1, B[i], i === N - 1 ? COL.red : COL.main); }
    };
    upd();
  },
  cobweb(host, g) {
    const f = compile(g.e), [lo, hi] = g.x;
    let a = g.a, n = g.n || 4;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "項の数を増やして, 青い曲線 y = f(x) と灰色の直線 y = x の間を進む線(橙)を見よう. 赤い点の x 座標が最後の項.";
    const row = part(host, "row"), plot = new Plot(host, [lo, hi, lo, hi]), out = part(host, "out");
    const terms = () => { const T = [a]; while (T.length < n && Math.abs(T[T.length - 1]) < 1e6) T.push(f(T[T.length - 1])); return T; };
    const upd = () => { const T = terms(); out.textContent = `第 ${T.length} 項: ${num(T[T.length - 1], 5)}`; plot.render(); };
    slider(row, { label: "項の数", min: 1, max: 20, step: 1, value: n, show: v => v, on: v => { n = v; upd(); } });
    slider(row, { label: "初項", min: g.r ? g.r[0] : lo, max: g.r ? g.r[1] : hi, step: 0.05, value: a, show: v => num(v, 2), on: v => { a = v; upd(); } });
    plot.draw = p => {
      p.seg(lo, lo, hi, hi, COL.gray, 1.5); p.curve(f);
      const T = terms();
      for (let i = 0; i + 1 < T.length; i++) { p.seg(T[i], i ? T[i] : 0, T[i], T[i + 1], COL.orange, 2); p.seg(T[i], T[i + 1], T[i + 1], T[i + 1], COL.orange, 2); }
      p.dot(T[T.length - 1], T.length > 1 ? T[T.length - 1] : 0, COL.red);
    };
    a = g.a; upd();
  },
  cpow(host, g) {
    const R = 1.3 * Math.max(1, g.r ** g.n, g.r), z = k => [g.r ** k * Math.cos(k * g.th), g.r ** k * Math.sin(k * g.th)];
    let n = 1;
    part(host, "note").textContent = g.n > 1 ? "累乗するごとに, 絶対値は何倍になり, 角はどれだけ増えるか見よう." : "複素数平面の上の位置と, 絶対値, 角を確かめよう.";
    const row = part(host, "row"), plot = new Plot(host, [-2 * R, 2 * R, -R, R], { square: true }), out = part(host, "out");
    const upd = () => { const [x, y] = z(n); out.textContent = `${n} 乗: 絶対値 ${num(g.r ** n, 3)}, 角 ${num(n * g.th * 180 / Math.PI, 1)}°, 実部 ${num(x, 3)}, 虚部 ${num(y, 3)}`; plot.render(); };
    if (g.n > 1) slider(row, { label: "何乗", min: 1, max: g.n, step: 1, value: 1, show: v => v, on: v => { n = v; upd(); } });
    plot.draw = p => {
      const c = p.cx; c.save(); c.strokeStyle = COL.gray; c.setLineDash([4, 4]); c.beginPath(); c.arc(p.X(0), p.Y(0), Math.abs(p.X(1) - p.X(0)), 0, 7); c.stroke(); c.restore();
      for (let k = 1; k <= n; k++) { const [x, y] = z(k); p.seg(0, 0, x, y, k === n ? COL.orange : COL.gray, k === n ? 3 : 1); p.dot(x, y, k === n ? COL.red : COL.main); }
    };
    upd();
  },
  ode(host, g) {
    const F = compile(g.e, ["t", "x"]), [a, b] = g.t, [lo, hi] = g.x, cut = a > 0 && a < 0.1 ? 0 : a;
    let [t0, x0] = g.P;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "赤い点を動かして, その点を通る解曲線を見よう. 灰色の短い線は, その点での傾き dx/dt を表す. 横軸は t, 縦軸は x.";
    const row = part(host, "row"), plot = new Plot(host, [cut, b, lo, hi]), out = part(host, "out");
    const solve = (T, X, end) => {                             // ルンゲ・クッタ法。図の外へ出るか, 傾きが急に変わったら止める
      const n = 1500, h = (end - T) / n, P = [[T, X]], big = 25 * (hi - lo) / (b - cut);
      for (let i = 0; i < n && h; i++) {
        const k1 = F(T, X), k2 = F(T + h / 2, X + h / 2 * k1), k3 = F(T + h / 2, X + h / 2 * k2), k4 = F(T + h, X + h * k3), y = X + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4);
        if (!Number.isFinite(y) || Math.abs(y - X) > (hi - lo) * 0.3 || y > hi + (hi - lo) || y < lo - (hi - lo)) break;
        if (Math.abs(k1) > big && k1 * F(T + h, y) < 0) break;
        T += h; X = y; P.push([T, X]);
      }
      return P;
    };
    const upd = () => { out.textContent = `点 (${num(t0, 2)}, ${num(x0, 2)}) での傾き dx/dt = ${num(F(t0, x0), 3)}`; plot.render(); };
    const st = (b - cut) / 80, sx = (hi - lo) / 100;
    slider(row, { label: "点の t", min: cut === a ? a : st, max: b, step: "any", value: t0, show: v => num(v, 2), on: v => { t0 = v; upd(); } });
    slider(row, { label: "点の x", min: lo, max: hi, step: "any", value: x0, show: v => num(v, 2), on: v => { x0 = Math.abs(v) < sx / 2 ? 0 : v; upd(); } });
    plot.draw = p => {
      const [l, r, d, u] = p.v, nx = Math.max(10, Math.round(p.w / 32)), ny = Math.max(8, Math.round(p.h / 32));
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
        const t = l + (r - l) * (i + 0.5) / nx, x = d + (u - d) * (j + 0.5) / ny, m = F(t, x);
        if (!Number.isFinite(m)) continue;
        const s = m * (p.h / (u - d)) / (p.w / (r - l)), q = 10 / Math.hypot(1, s) / p.w * (r - l);      // 画面の上で長さをそろえる
        p.seg(t - q, x - q * m, t + q, x + q * m, "#b3bcc5", 1.5);
      }
      for (const end of [cut, b]) {
        const P = solve(t0, x0, end);
        for (let i = 3; i < P.length + 2; i += 3) { const A = P[i - 3], B = P[Math.min(i, P.length - 1)]; p.seg(...A, ...B, COL.main, 3); }
      }
      p.dot(t0, x0, COL.red);
    };
    upd();
  },
  ode2(host, g) {
    const fx = compile(g.fx, ["t", "x", "y"]), fy = compile(g.fy, ["t", "x", "y"]), [a, b] = g.t, [lo, hi] = g.x, [t0] = g.P;
    let [, x0, y0] = g.P;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + (g.sys ? "t = 0 での x, y の値を変えて, 解 x (青), y (橙)のグラフを見よう." : `t = ${num(t0, 3)} での x の値と傾き dx/dt を変えて, 解のグラフを見よう.`) + " 横軸は t.";
    const row = part(host, "row"), plot = new Plot(host, [a, b, lo, hi]), out = part(host, "out");
    const solve = end => {                                     // ルンゲ・クッタ法
      const n = 2000, h = (end - t0) / n, P = [[t0, x0, y0]], M = 20 * (hi - lo);
      let T = t0, X = x0, Y = y0;
      for (let i = 0; i < n && h; i++) {
        const k1 = fx(T, X, Y), l1 = fy(T, X, Y), q = h / 2;
        const k2 = fx(T + q, X + q * k1, Y + q * l1), l2 = fy(T + q, X + q * k1, Y + q * l1), k3 = fx(T + q, X + q * k2, Y + q * l2), l3 = fy(T + q, X + q * k2, Y + q * l2);
        const k4 = fx(T + h, X + h * k3, Y + h * l3), l4 = fy(T + h, X + h * k3, Y + h * l3);
        X += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); Y += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4); T += h;
        if (!Number.isFinite(X) || !Number.isFinite(Y) || Math.abs(X) > M) break;
        P.push([T, X, Y]);
      }
      return P;
    };
    const upd = () => { out.textContent = g.sys ? `x(0) = ${num(x0, 2)}, y(0) = ${num(y0, 2)}` : `t = ${num(t0, 3)} のとき x = ${num(x0, 2)}, dx/dt = ${num(y0, 2)}`; plot.render(); };
    const w = Math.max(6, Math.ceil(Math.abs(y0)) + 2), near = v => Math.abs(v) < 0.04 ? 0 : v;
    slider(row, { label: g.sys ? "x(0)" : "x の値", min: lo, max: hi, step: "any", value: x0, show: v => num(v, 2), on: v => { x0 = near(v); upd(); } });
    slider(row, { label: g.sys ? "y(0)" : "傾き", min: -w, max: w, step: "any", value: y0, show: v => num(v, 2), on: v => { y0 = near(v); upd(); } });
    plot.draw = p => {
      for (const end of [a, b]) {
        const P = solve(end);
        for (let i = 4; i < P.length + 3; i += 4) {
          const A = P[i - 4], B = P[Math.min(i, P.length - 1)];
          p.seg(A[0], A[1], B[0], B[1], COL.main, 3);
          if (g.sys) p.seg(A[0], A[2], B[0], B[2], COL.orange, 3);
        }
      }
      const d = (b - a) / 14;
      if (g.sys) p.dot(t0, y0, COL.orange); else p.seg(t0 - d, x0 - d * y0, t0 + d, x0 + d * y0, COL.orange, 2);
      for (const [T, X] of g.goal || []) p.dot(T, X, COL.green);
      p.dot(t0, x0, COL.red);
    };
    upd();
  },
  surf(host, g) {
    const f = compile(g.e, ["x", "y"]), [a, b] = g.x, [c, d] = g.y, [lo, hi] = g.z, [lx, ly] = g.names || ["x", "y"], N = 32;
    let [px, py] = g.P, rot = g.rot ?? 0.55, tilt = 0.6;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "図をなぞると回転する. 点を動かして" + (g.plane ? ", 接平面(橙)の傾きを調べよう." : ", 切り口の曲線(赤, 緑)と接線の傾きを調べよう.");
    const row = part(host, "row"), cv = document.createElement("canvas");
    cv.setAttribute("role", "img"); cv.setAttribute("aria-label", "曲面"); host.append(cv);
    const out = part(host, "out"), ctx = cv.getContext("2d");
    const ok = (x, y) => { const z = f(x, y); return z >= lo && z <= hi ? z : NaN; };
    const h = 1e-4, fx = (x, y) => (f(x + h, y) - f(x - h, y)) / (2 * h), fy = (x, y) => (f(x, y + h) - f(x, y - h)) / (2 * h);
    let W = 1, H = 1;
    const proj = (x, y, z) => {
      const X = (x - (a + b) / 2) / (b - a), Y = (y - (c + d) / 2) / (d - c), Z = (z - (lo + hi) / 2) / (hi - lo) * 0.85;
      const u = X * Math.cos(rot) - Y * Math.sin(rot), v = -(X * Math.sin(rot) + Y * Math.cos(rot)), s = Math.min(W * 0.66, H * 0.7);   // v: 手前への距離
      return [W / 2 + u * s, H / 2 + (v * Math.sin(tilt) * 0.9 - Z * Math.cos(tilt)) * s, v * Math.cos(tilt) + Z * Math.sin(tilt)];
    };
    const path = (P, col, w, dash = []) => {
      ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.setLineDash(dash); ctx.beginPath();
      let on = false;
      for (const q of P) { if (!q.every(Number.isFinite)) { on = false; continue; } const [X, Y] = proj(...q); ctx[on ? "lineTo" : "moveTo"](X, Y); on = true; }
      ctx.stroke(); ctx.restore();
    };
    const render = () => {
      const r = cv.getBoundingClientRect(), k = window.devicePixelRatio || 1;
      if (!r.width) return;
      W = r.width; H = r.height; cv.width = Math.round(W * k); cv.height = Math.round(H * k); ctx.setTransform(k, 0, 0, k, 0, 0);
      // 床と軸
      path([[a, c, lo], [b, c, lo], [b, d, lo], [a, d, lo], [a, c, lo]], "#c4ccd4", 1);
      for (const [x, y] of [[a, c], [b, c], [b, d], [a, d]]) path([[x, y, lo], [x, y, hi]], "#e1e6eb", 1);
      // 曲面の小さな四角形を, 奥から順にぬる
      const Q = [], at = (i, j) => { const x = a + (b - a) * i / N, y = c + (d - c) * j / N; return [x, y, f(x, y)]; };
      for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
        const V = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)];
        if (!V.every(v => Number.isFinite(v[2])) || !V.some(v => v[2] >= lo && v[2] <= hi)) continue;
        for (const v of V) v[2] = Math.max(lo, Math.min(hi, v[2]));
        const S = V.map(v => proj(...v)), m = (V.reduce((p, v) => p + v[2], 0) / 4 - lo) / (hi - lo);
        Q.push([S.reduce((p, v) => p + v[2], 0), S, m]);
      }
      Q.sort((p, q) => p[0] - q[0]);
      for (const [, S, m] of Q) {
        ctx.beginPath(); S.forEach(([X, Y], i) => ctx[i ? "lineTo" : "moveTo"](X, Y)); ctx.closePath();
        ctx.fillStyle = `hsla(207, 60%, ${88 - 42 * m}%, .88)`; ctx.fill(); ctx.strokeStyle = "rgba(255,255,255,.65)"; ctx.lineWidth = 0.7; ctx.stroke();
      }
      const z = f(px, py), p = fx(px, py), q = fy(px, py), L = (b - a) * 0.28, M = (d - c) * 0.28, line = [];
      for (let i = 0; i <= 80; i++) line.push(a + (b - a) * i / 80);
      path(line.map(x => [x, py, ok(x, py)]), COL.red, 2.5); path(line.map((_, i) => { const y = c + (d - c) * i / 80; return [px, y, ok(px, y)]; }), COL.green, 2.5);
      if (Number.isFinite(z) && Number.isFinite(p) && Number.isFinite(q)) {
        if (g.plane) {
          const R = [[-L, -M], [L, -M], [L, M], [-L, M]].map(([u, v]) => proj(px + u, py + v, z + p * u + q * v));
          ctx.beginPath(); R.forEach(([X, Y], i) => ctx[i ? "lineTo" : "moveTo"](X, Y)); ctx.closePath(); ctx.fillStyle = "rgba(224,123,0,.38)"; ctx.fill(); ctx.strokeStyle = COL.orange; ctx.lineWidth = 1.5; ctx.stroke();
        } else { path([[px - L, py, z - p * L], [px + L, py, z + p * L]], COL.red, 2, [6, 4]); path([[px, py - M, z - q * M], [px, py + M, z + q * M]], COL.green, 2, [6, 4]); }
        const [X, Y] = proj(px, py, z); ctx.beginPath(); ctx.arc(X, Y, 5.5, 0, 7); ctx.fillStyle = "#333"; ctx.fill();
      }
      ctx.fillStyle = "#4a5763"; ctx.font = "italic 15px serif"; ctx.textAlign = "center";
      const mx = (a + b) / 2, my = (c + d) / 2, e = 0.09;
      for (const [n, q3] of [[lx, [mx, Math.cos(rot) > 0 ? c - (d - c) * e : d + (d - c) * e, lo]], [ly, [Math.sin(rot) > 0 ? a - (b - a) * e : b + (b - a) * e, my, lo]], ["z", [a, d, hi + (hi - lo) * 0.06]]]) { const [X, Y] = proj(...q3); ctx.fillText(n, X, Y + 5); }
    };
    const upd = () => { out.textContent = `${lx} = ${num(px, 2)}, ${ly} = ${num(py, 2)} のとき z = ${num(f(px, py), 3)}　${lx} 方向の傾き(赤) ${num(fx(px, py), 3)}　${ly} 方向の傾き(緑) ${num(fy(px, py), 3)}`; render(); };
    const near = v => Math.round(v * 20) / 20;
    slider(row, { label: lx, min: a, max: b, step: "any", value: px, show: v => num(near(v), 2), on: v => { px = near(v); upd(); } });
    slider(row, { label: ly, min: c, max: d, step: "any", value: py, show: v => num(near(v), 2), on: v => { py = near(v); upd(); } });
    let drag = null;
    cv.addEventListener("pointerdown", e => { drag = [e.clientX, e.clientY, rot, tilt]; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener("pointermove", e => { if (!drag) return; rot = drag[2] + (e.clientX - drag[0]) / 120; tilt = Math.max(0.05, Math.min(1.45, drag[3] + (e.clientY - drag[1]) / 150)); render(); });
    for (const ev of ["pointerup", "pointercancel"]) cv.addEventListener(ev, () => { drag = null; });
    new ResizeObserver(render).observe(cv);
    upd();
  },
  ray(host, g) {
    const f = compile(g.e, ["x", "y"]), R = 1;
    let th = 0.5, r = 1;
    part(host, "note").textContent = "点 (x, y) を, いろいろな方向から原点に近づけて, 値がどうなるか見よう.";
    const row = part(host, "row"), plot = new Plot(host, [-1.2, 1.2, -1.2, 1.2], { square: true }), out = part(host, "out");
    const upd = () => { const x = r * Math.cos(th), y = r * Math.sin(th); out.textContent = `方向 ${num(th * 180 / Math.PI, 0)}°, 原点からの距離 ${num(r, 3)} のとき z = ${num(f(x, y), 4)}`; plot.render(); };
    slider(row, { label: "方向", min: 0, max: 360, step: 5, value: 30, show: v => `${v}°`, on: v => { th = v * Math.PI / 180; upd(); } });
    slider(row, { label: "距離", min: 0, max: 60, step: 1, value: 0, show: v => num(R * 10 ** (-v / 20), 3), on: v => { r = R * 10 ** (-v / 20); upd(); } });
    th = Math.PI / 6;
    plot.draw = p => { p.seg(0, 0, 2 * Math.cos(th), 2 * Math.sin(th), COL.orange, 2, [6, 4]); p.dot(0, 0, COL.gray, true); p.dot(r * Math.cos(th), r * Math.sin(th), COL.red); };
    upd();
  },
  level2(host, g) {
    // f(x, y, k) = 0 の曲線。k: 動かす定数, base: 条件の曲線, family: うすくかく k の値, P: 接線をかく点
    const f = compile(g.e, ["x", "y", "k"]), base = g.base && compile(g.base, ["x", "y"]);
    let k = g.k ? g.k.init : 0;
    part(host, "note").textContent = g.note;
    const row = part(host, "row"), plot = new Plot(host, g.view, { square: !g.free }), out = part(host, "out");
    const draw = (p, F, col, w) => {                             // 小さな正方形ごとに F = 0 の線分をかく
      const c = p.cx, [a, b, lo, hi] = p.v, nx = Math.min(160, Math.round(p.w / 4)), ny = Math.max(20, Math.round(nx * p.h / p.w)), V = [];
      for (let j = 0; j <= ny; j++) { V.push([]); for (let i = 0; i <= nx; i++) V[j].push(F(a + (b - a) * i / nx, lo + (hi - lo) * j / ny)); }
      const M = V.flat().filter(Number.isFinite).map(Math.abs).sort((p, q) => p - q), big = (M[M.length >> 1] || 1) * 40;
      c.save(); c.strokeStyle = col; c.lineWidth = w; c.lineCap = "round"; c.beginPath();
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
        const q = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], v = q.map(([m, n]) => V[n][m]), T = [];
        if (!v.every(z => Number.isFinite(z) && Math.abs(z) < big)) continue;
        for (let e = 0; e < 4; e++) { const n = (e + 1) % 4; if (v[e] > 0 !== v[n] > 0) { const r = v[e] / (v[e] - v[n]); T.push([q[e][0] + r * (q[n][0] - q[e][0]), q[e][1] + r * (q[n][1] - q[e][1])]); } }
        for (let e = 0; e + 1 < T.length; e += 2) { c.moveTo(T[e][0] / nx * p.w, p.h - T[e][1] / ny * p.h); c.lineTo(T[e + 1][0] / nx * p.w, p.h - T[e + 1][1] / ny * p.h); }
      }
      c.stroke(); c.restore();
    };
    const upd = () => { out.textContent = g.k ? `${g.k.name} = ${num(k, 2)}` : ""; plot.render(); };
    if (g.k) slider(row, { label: g.k.name, min: g.k.min, max: g.k.max, step: "any", value: k, show: v => num(v, 2), on: v => { k = v; upd(); } });
    plot.draw = p => {
      for (const q of g.family || []) draw(p, (x, y) => f(x, y, q), "#a9c3d8", 1);
      if (base) draw(p, base, COL.main, 3);
      draw(p, (x, y) => f(x, y, k), base || g.family ? COL.orange : COL.main, 3);
      if (g.P) {
        const [x, y] = g.P, h = 1e-4, u = (f(x + h, y, k) - f(x - h, y, k)) / (2 * h), v = (f(x, y + h, k) - f(x, y - h, k)) / (2 * h), L = 3 * (p.v[1] - p.v[0]) / Math.hypot(u, v);
        p.seg(x - v * L, y + u * L, x + v * L, y - u * L, COL.orange, 2.5); p.dot(x, y, COL.red);
      }
    };
    upd();
  },
  region(host, g) {
    // 領域 a ≦ x ≦ b, lo(x) ≦ y ≦ hi(x) (swap のときは x と y を入れかえたもの)。f があれば切り口の面積も出す
    const V = g.swap ? "y" : "x", lo = compile(g.lo, [V]), hi = compile(g.hi, [V]), f = g.f && compile(g.f, ["x", "y"]), { a, b } = g;
    const inD = (x, y) => { const [s, t] = g.swap ? [y, x] : [x, y]; return s >= a - 1e-9 && s <= b + 1e-9 && t >= lo(s) - 1e-9 && t <= hi(s) + 1e-9; };
    let R = [Infinity, -Infinity, Infinity, -Infinity], P = [], dir = g.swap ? "h" : "v";
    for (let i = 0; i <= 200; i++) { const s = a + (b - a) * i / 200; P.push([s, lo(s)]); }
    for (let i = 200; i >= 0; i--) { const s = a + (b - a) * i / 200; P.push([s, hi(s)]); }
    if (g.swap) P = P.map(([s, t]) => [t, s]);
    for (const [x, y] of P) R = [Math.min(R[0], x), Math.max(R[1], x), Math.min(R[2], y), Math.max(R[3], y)];
    const mx = (R[1] - R[0]) * 0.18, my = (R[3] - R[2]) * 0.18;
    part(host, "note").textContent = (g.note ? g.note + " " : "") + "領域 D を縦に切る線(赤)と横に切る線(緑)を動かして, 積分の範囲を確かめよう." + (g.G ? " 橙の点が重心." : "");
    const row = part(host, "row"), plot = new Plot(host, [Math.min(R[0], 0) - mx, R[1] + mx, Math.min(R[2], 0) - my, R[3] + my]), out = part(host, "out");
    let x0 = R[0] + 0.4 * (R[1] - R[0]), y0 = R[2] + 0.4 * (R[3] - R[2]);
    const span = d => {                                        // 線が領域を通る範囲
      const [p, q] = d === "v" ? [R[2], R[3]] : [R[0], R[1]], T = [];
      for (let i = 0; i <= 2000; i++) { const t = p + (q - p) * i / 2000; if (d === "v" ? inD(x0, t) : inD(t, y0)) T.push(t); }
      return T.length > 1 ? [T[0], T[T.length - 1]] : null;
    };
    const upd = () => {
      const v = span("v"), h = span("h"), S = [];
      if (v) S.push(`x = ${num(x0, 2)} のとき ${num(v[0], 2)} ≦ y ≦ ${num(v[1], 2)}`);
      if (h) S.push(`y = ${num(y0, 2)} のとき ${num(h[0], 2)} ≦ x ≦ ${num(h[1], 2)}`);
      if (f) {
        const s = dir === "v" ? x0 : y0, p = lo(s), q = hi(s); let A = 0;
        for (let i = 0; i <= 200; i++) { const t = p + (q - p) * i / 200; A += (i % 200 ? (i % 2 ? 4 : 2) : 1) * (g.swap ? f(t, s) : f(s, t)); }
        S.push(`${dir === "v" ? "縦" : "横"}の線に沿った積分の値 ${num(A * (q - p) / 600, 3)}`);
      }
      out.textContent = S.join("　"); plot.render();
    };
    slider(row, { label: "縦の線 x", min: R[0], max: R[1], step: "any", value: x0, show: v => num(v, 2), on: v => { x0 = v; upd(); } });
    slider(row, { label: "横の線 y", min: R[2], max: R[3], step: "any", value: y0, show: v => num(v, 2), on: v => { y0 = v; upd(); } });
    plot.draw = p => {
      const c = p.cx; c.save(); c.beginPath(); P.forEach(([x, y], i) => c[i ? "lineTo" : "moveTo"](p.X(x), p.Y(y))); c.closePath();
      c.fillStyle = "rgba(31,119,180,.22)"; c.fill(); c.strokeStyle = COL.main; c.lineWidth = 2.5; c.stroke(); c.restore();
      const v = span("v"), h = span("h");
      if (v) { p.seg(x0, v[0], x0, v[1], COL.red, 3.5); p.dot(x0, v[0], COL.red); p.dot(x0, v[1], COL.red); }
      if (h) { p.seg(h[0], y0, h[1], y0, COL.green, 3.5); p.dot(h[0], y0, COL.green); p.dot(h[1], y0, COL.green); }
      if (g.G) p.dot(g.G[0], g.G[1], COL.orange);
    };
    upd();
  },
  map(host, g) {
    // (u, v) の長方形の網目を (x, y) 平面にうつす。1つのます目の面積と Δu Δv の比を見る
    const fx = compile(g.fx, ["u", "v"]), fy = compile(g.fy, ["u", "v"]), [a, b] = g.u, [c, d] = g.v, [nu, nv] = g.names || ["u", "v"], N = 8;
    const du = (b - a) / N, dv = (d - c) / N, R = [Infinity, -Infinity, Infinity, -Infinity], at = (u, v) => [fx(u, v), fy(u, v)];
    for (let i = 0; i <= 64; i++) for (let j = 0; j <= 64; j++) { const [x, y] = at(a + (b - a) * i / 64, c + (d - c) * j / 64); R[0] = Math.min(R[0], x); R[1] = Math.max(R[1], x); R[2] = Math.min(R[2], y); R[3] = Math.max(R[3], y); }
    const half = Math.max((R[1] - R[0]) * 0.6, (R[3] - R[2]) * 1.35), mx = (R[0] + R[1]) / 2, my = (R[2] + R[3]) / 2;
    part(host, "note").textContent = `領域 D を ${nu}, ${nv} の値で分けた図. 橙のます目を動かして, 面積の比を調べよう.`;
    const row = part(host, "row"), plot = new Plot(host, [mx - half, mx + half, my - half, my + half], { square: true }), out = part(host, "out");
    let i = 4, j = 2;
    const cell = () => {
      const P = [], u = a + i * du, v = c + j * dv, M = 16;
      for (let k = 0; k < M; k++) P.push(at(u + du * k / M, v));
      for (let k = 0; k < M; k++) P.push(at(u + du, v + dv * k / M));
      for (let k = 0; k < M; k++) P.push(at(u + du - du * k / M, v + dv));
      for (let k = 0; k < M; k++) P.push(at(u, v + dv - dv * k / M));
      return P;
    };
    const upd = () => {
      const P = cell(), u = a + i * du, v = c + j * dv; let S = 0;
      P.forEach(([x, y], k) => { const [X, Y] = P[(k + 1) % P.length]; S += x * Y - X * y; });
      S = Math.abs(S) / 2;
      out.textContent = `${nu}: ${num(u, 3)} から ${num(u + du, 3)}, ${nv}: ${num(v, 3)} から ${num(v + dv, 3)}　ます目の面積 ${num(S, 4)}　Δ${nu} Δ${nv} = ${num(du * dv, 4)}　比 ${num(S / (du * dv), 4)}`;
      plot.render();
    };
    slider(row, { label: nu + " の番号", min: 1, max: N, step: 1, value: i + 1, show: v => v, on: v => { i = v - 1; upd(); } });
    slider(row, { label: nv + " の番号", min: 1, max: N, step: 1, value: j + 1, show: v => v, on: v => { j = v - 1; upd(); } });
    plot.draw = p => {
      const k = p.cx; k.save(); k.beginPath(); cell().forEach(([x, y], m) => k[m ? "lineTo" : "moveTo"](p.X(x), p.Y(y))); k.closePath();
      k.fillStyle = "rgba(224,123,0,.55)"; k.fill(); k.strokeStyle = COL.main; k.lineWidth = 1.5;
      for (let m = 0; m <= N; m++) for (const s of [0, 1]) {
        k.beginPath();
        for (let t = 0; t <= 60; t++) { const [x, y] = s ? at(a + (b - a) * t / 60, c + m * dv) : at(a + m * du, c + (d - c) * t / 60); k[t ? "lineTo" : "moveTo"](p.X(x), p.Y(y)); }
        k.stroke();
      }
      k.restore();
    };
    upd();
  },
  riemann(host, g) {
    const f = compile(g.e), { a, b } = g, N = [...new Set([1, 2, 3, 4, 6, 10, 20, 50, 100, g.n])].sort((p, q) => p - q);
    let n = g.n;
    const row = part(host, "row"), m = (b - a) * 0.1, plot = new Plot(host, [a - m, b + m, ...autoY([f], a, b, [0, f(a), f(b)])]), out = part(host, "out");
    const upd = () => { const d = (b - a) / n; let s = 0; for (let k = 0; k < n; k++) s += f(a + (k + g.r) * d) * d; out.textContent = `n = ${n} のとき, 長方形の面積の和: ${num(s)}`; plot.render(); };
    slider(row, { label: "分ける数 n", min: 0, max: N.length - 1, step: 1, value: N.indexOf(n), show: i => N[i], on: i => { n = N[i]; upd(); } });
    plot.draw = p => { const d = (b - a) / n; for (let k = 0; k < n; k++) p.rect(a + k * d, a + (k + 1) * d, f(a + (k + g.r) * d), n <= 50); p.curve(f); };
    upd();
  },
  mean(host, g) {
    const f = compile(g.e), { a, b } = g, n = 2000, d = (b - a) / n;
    let K = 0, t = a + (b - a) * 0.25;
    for (let i = 0; i < n; i++) K += f(a + (i + 0.5) * d) / n;
    part(host, "note").textContent = "c を動かして, 長方形の面積が定積分と等しくなるところをさがそう.";
    const row = part(host, "row"), m = (b - a) * 0.08, plot = new Plot(host, [a - m, b + m, ...autoY([f], a, b, [0, f(b)])]), out = part(host, "out");
    const upd = () => { out.textContent = `長方形の面積 ${num(f(t) * (b - a), 2)}　定積分 ${num(K * (b - a), 2)}`; plot.render(); };
    const sl = slider(row, { label: "c", min: a, max: b, step: (b - a) / 300, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => { p.fill(f, a, b); p.curve(f); const y = f(t); p.seg(a, y, b, y, COL.orange, 2.5); p.seg(a, 0, a, y, COL.orange, 2.5); p.seg(b, 0, b, y, COL.orange, 2.5); p.dot(t, y, COL.red); };
    t = sl.get(); upd();
  },
  concave(host, g) {
    const f = compile(g.e), h = (g.x[1] - g.x[0]) * 1e-3, d = x => (f(x + h) - f(x - h)) / (2 * h), dd = x => (f(x + h) - 2 * f(x) + f(x - h)) / (h * h);
    let t = g.t;
    const st = g.x[1] - g.x[0] >= 4 ? 0.05 : 0.01;
    const row = part(host, "row"), plot = new Plot(host, [...g.x, ...autoY([f], ...g.x, [0])]), out = part(host, "out");
    const upd = () => {
      const k = dd(t), w = !Number.isFinite(k) ? "この点では値がない" : Math.abs(k) < 1e-5 ? "f ″(x) は 0" : k > 0 ? "f ″(x) > 0 で, 下に凸(緑)" : "f ″(x) < 0 で, 上に凸(青)";
      out.textContent = `x = ${num(t, 2)} のとき f(x) = ${num(f(t))}, 接線の傾き ${num(d(t), 3)}. ${w}`; plot.render();
    };
    const sl = slider(row, { label: "x", min: Math.ceil(g.x[0] / st) * st, max: g.x[1], step: st, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      p.curve(x => dd(x) >= 0 ? f(x) : NaN, COL.green, { width: 4 }); p.curve(x => dd(x) <= 0 ? f(x) : NaN, COL.main, { width: 4 });
      const y = f(t), m = d(t), w = (p.v[1] - p.v[0]) * 0.18;
      if (Number.isFinite(y) && Number.isFinite(m)) p.seg(t - w, y - m * w, t + w, y + m * w, COL.orange, 2.5);
      p.dot(t, y, COL.red);
    };
    t = sl.get(); upd();
  },
  inverse(host, g) {
    const f0 = compile(g.e), dom = g.dom || [-Infinity, Infinity], f = x => x < dom[0] - 1e-3 || x > dom[1] + 1e-3 ? NaN : f0(x), d = compile(g.d), R = g.r;
    let t = g.t;
    const row = part(host, "row"), plot = new Plot(host, [-R, R, -R, R], { equal: true }), out = part(host, "out");
    const upd = () => {
      const q = f(t), m = d(t);
      out.textContent = Number.isFinite(q) ? `もとの関数(青)の点 (${num(t, 2)}, ${num(q, 2)}) での傾き ${num(m, 3)}　逆関数(緑)の点 (${num(q, 2)}, ${num(t, 2)}) での傾き ${Math.abs(m) < 1e-9 ? "なし" : num(1 / m, 3)}` : "この点では値がない";
      plot.render();
    };
    slider(row, { label: "x", min: Math.max(-Math.min(R, 5), dom[0]), max: Math.min(R, 5, dom[1]), step: g.dom ? 0.01 : 0.05, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      const c = p.cx, B = p.v[1];
      p.seg(-B, -B, B, B, COL.gray, 1, [4, 4]); p.curve(f);
      c.strokeStyle = COL.green; c.lineWidth = 2.5; c.beginPath();
      for (let i = 0, on = false; i <= 1200; i++) { const s = -R + 2 * R * i / 1200, y = f(s); if (!Number.isFinite(y) || Math.abs(y) > 2 * B) { on = false; continue; } if (on) c.lineTo(p.X(y), p.Y(s)); else c.moveTo(p.X(y), p.Y(s)); on = true; }
      c.stroke();
      const q = f(t), m = d(t), w = R * 0.35 / Math.hypot(1, m);
      if (!Number.isFinite(q)) return;
      p.seg(t - w, q - m * w, t + w, q + m * w, COL.orange, 3); p.seg(q - m * w, t - w, q + m * w, t + w, COL.orange, 3);
      p.dot(t, q, COL.red); p.dot(q, t, COL.red);
    };
    upd();
  },
  params(host, g) {
    const names = g.params.map(p => p.name), F = compile(g.curve, ["x", ...names]), G = g.curve2 && compile(g.curve2, ["x", ...names]), val = g.params.map(p => p.init);
    const base = g.base && compile(g.base);
    part(host, "note").textContent = g.note;
    const row = part(host, "row"), plot = new Plot(host, g.view, { pi: g.pi });
    g.params.forEach((p, i) => slider(row, { label: p.name, min: p.min, max: p.max, step: p.step, value: p.init, show: v => p.pi ? piText(v) : num(v, 2), on: v => { val[i] = v; plot.render(); } }));
    plot.draw = p => {
      if (base) p.curve(base, COL.main, { width: 6 });
      if (G) {
        p.curve(x => F(x, ...val), COL.main, { width: 3, to: g.at }); p.curve(x => G(x, ...val), COL.orange, { width: 3, from: g.at });
        p.dot(g.at, F(g.at, ...val), COL.main); p.dot(g.at, G(g.at, ...val), COL.orange); return;
      }
      p.curve(x => F(x, ...val), COL.orange, base ? { dash: [7, 5] } : {});
      if (g.target) p.dot(...g.target, COL.red, true);
    };
  },
  tangent(host, g) {
    const f = compile(g.e), d = compile(g.d), cx0 = g.t, w = (g.x[1] - g.x[0]) / 2;
    let t = g.t;
    const eq = !!g.normal, mid = f(cx0), must = [f(cx0), ...(g.P ? [g.P[1]] : [])];
    const note = part(host, "note"), row = part(host, "row");
    if (g.P) note.textContent = `接点を動かして, 接線が点 (${num(g.P[0])}, ${num(g.P[1])}) を通るところをさがそう.`;
    if (g.goal !== undefined) note.textContent = `接点を動かして, 傾きが ${num(g.goal)} になるところをさがそう.`;
    const view = eq ? null : [...g.x, ...autoY([f], ...g.x, must)];
    const plot = new Plot(host, view || [cx0 - w, cx0 + w, mid - w * 0.45, mid + w * 0.45], { square: eq }), out = part(host, "out");
    const lin = (m, k) => {
      const a = num(m, 3), b = num(Math.abs(k), 3), mx = a === "0" ? "" : a === "1" ? "x" : a === "−1" ? "−x" : `${a}x`;
      return "y = " + (!mx ? (k < 0 && b !== "0" ? "−" : "") + b : b === "0" ? mx : `${mx} ${k < 0 ? "−" : "+"} ${b}`);
    };
    const upd = () => {
      const y = f(t), m = d(t);
      out.textContent = `接点 (${num(t, 2)}, ${num(y, 3)})　接線 ${lin(m, y - m * t)}` + (eq ? (Math.abs(m) < 1e-9 ? `　法線 x = ${num(t, 2)}` : `　法線 ${lin(-1 / m, y + t / m)}`) : "")
        + (g.P ? `　x = ${num(g.P[0])} での接線の高さ ${num(y + m * (g.P[0] - t), 3)}` : "");
      plot.render();
    };
    const sl = slider(row, { label: "接点の x 座標", min: Math.round(g.x[0] * 20) / 20, max: g.x[1], step: 0.05, value: t, show: v => num(v, 2), on: v => { t = v; upd(); } });
    plot.draw = p => {
      p.curve(f);
      const y = f(t), m = d(t), R = 2 * (p.v[1] - p.v[0]);
      if (!Number.isFinite(y) || !Number.isFinite(m)) return;
      const l = R / Math.hypot(1, m);
      p.seg(t - R, y - m * R, t + R, y + m * R, COL.orange, 2.5);
      if (eq) p.seg(t + m * l, y - l, t - m * l, y + l, COL.green, 2.5);
      if (g.P) p.dot(...g.P, COL.green);
      p.dot(t, y, COL.red);
    };
    t = sl.get(); upd();
  },
  level(host, g) {
    const f = compile(g.e), pad = (g.hi - g.lo) * 0.5 + 1;
    let k = (g.lo + g.hi) / 2;
    const row = part(host, "row"), plot = new Plot(host, [...g.x, g.lo - pad, g.hi + pad]), out = part(host, "out");
    const roots = () => { const r = [], N = 20000, a = -50, b = 50; let p = f(a) - k; for (let i = 1; i <= N; i++) { const x = a + (b - a) * i / N, y = f(x) - k; if (y === 0 || p * y < 0) r.push(x); p = y === 0 ? 0 : y; } return r; };
    const upd = () => { const e = 1e-9, n = Math.abs(k - g.lo) < e || Math.abs(k - g.hi) < e ? 2 : k > g.lo && k < g.hi ? 3 : 1; out.textContent = `k = ${num(k, 2)} のとき, 異なる実数解は ${n} 個`; plot.render(); };
    const sl = slider(row, { label: "k", min: Math.floor(g.lo - pad * 0.8), max: Math.ceil(g.hi + pad * 0.8), step: 0.5, value: k, show: v => num(v, 2), on: v => { k = v; upd(); } });
    plot.draw = p => { p.curve(f); p.seg(p.v[0], k, p.v[1], k, COL.orange, 2.5); for (const x of roots()) p.dot(x, k, COL.red); };
    k = sl.get(); upd();
  },
  bisect(host, g) {
    const f = compile(g.e), S = [[g.a, g.b]];
    for (let i = 0; i < 12; i++) { const [a, b] = S[i], c = (a + b) / 2; S.push((f(a) < 0) === (f(c) < 0) ? [c, b] : [a, c]); }
    let n = 0;
    const w = g.b - g.a, row = part(host, "row"), plot = new Plot(host, [g.a - 0.15 * w, g.b + 0.15 * w, ...autoY([f], g.a, g.b, [0])]), out = part(host, "out");
    const upd = () => { const [a, b] = S[n]; out.textContent = `${n}回後: ${num(a, 5)} < x < ${num(b, 5)}　幅 ${num(b - a, 5)}　中点での値 ${num(f((a + b) / 2), 5)}`; plot.render(); };
    slider(row, { label: "回数", min: 0, max: 12, step: 1, value: 0, show: v => v, on: v => { n = v; upd(); } });
    plot.draw = p => {
      const [a, b] = S[n], c = p.cx; c.fillStyle = "rgba(44,160,44,.15)"; c.fillRect(p.X(a), 0, Math.max(2, p.X(b) - p.X(a)), p.h);
      p.curve(f); p.dot(a, f(a), COL.green); p.dot(b, f(b), COL.green); p.dot((a + b) / 2, f((a + b) / 2), COL.red, true);
    };
    upd();
  },
  newton(host, g) {
    const f = compile(g.e), d = compile(g.d), X = [g.x0];
    for (let i = 0; i < 6; i++) X.push(X[i] - f(X[i]) / d(X[i]));
    let n = 1;
    const y0 = f(g.x0), y1 = f(X[1]), M = Math.max(Math.abs(y0), Number.isFinite(y1) ? Math.min(Math.abs(y1), 4 * Math.abs(y0)) : 0, 1) * 1.3;
    const row = part(host, "row"), plot = new Plot(host, [Math.min(g.x[0], X[1] - 0.5), Math.max(g.x[1], g.x0 + 0.5), -M, M]), out = part(host, "out");
    const upd = () => { out.textContent = X.slice(0, n + 1).map((v, i) => `x${"₀₁₂₃₄₅₆"[i]} = ${num(v, 8)}`).join("　"); plot.render(); };
    slider(row, { label: "回数", min: 0, max: 6, step: 1, value: 1, show: v => v, on: v => { n = v; upd(); } });
    plot.draw = p => {
      p.curve(f);
      for (let i = 0; i < n; i++) { p.seg(X[i], 0, X[i], f(X[i]), COL.gray, 1, [3, 3]); p.seg(X[i], f(X[i]), X[i + 1], 0, COL.orange, 2); }
      for (let i = 0; i <= n; i++) p.dot(X[i], f(X[i]), COL.red);
    };
    upd();
  },
  circle(host, g) {
    const a = g.angles.map(x => x[1]), cols = g.combos.length === 1 ? [COL.red] : g.combos.length === 2 ? [COL.main, COL.red] : [COL.main, COL.green, COL.red];
    const row = part(host, "row"), plot = new Plot(host, [-1.25, 1.25, -1.25, 1.25], { equal: true }), out = part(host, "out");
    const ang = co => co.reduce((s, c, i) => s + c * a[i], 0);
    const upd = () => {
      out.replaceChildren(...g.combos.map(([n, co], i) => {
        const t = ang(co), d = document.createElement("div"); d.style.color = cols[i];
        d.textContent = `${n}: cos = ${num(Math.cos(t), 3)}, sin = ${num(Math.sin(t), 3)}, tan = ${Math.abs(Math.cos(t)) < 1e-4 ? "なし" : num(Math.tan(t), 3)}`; return d;
      }));
      plot.render();
    };
    g.angles.forEach(([n, v], i) => slider(row, { label: n, min: 0, max: 6.28, step: 0.001, value: v, show: piText, on: t => { a[i] = t; upd(); } }));
    plot.draw = p => {
      const c = p.cx; c.strokeStyle = COL.gray; c.lineWidth = 1.5; c.beginPath(); c.arc(p.X(0), p.Y(0), p.X(1) - p.X(0), 0, 7); c.stroke();
      g.combos.forEach(([n, co], i) => {
        const t = ang(co), x = Math.cos(t), y = Math.sin(t);
        p.seg(x, 0, x, y, cols[i], 1.5, [4, 4]); p.seg(0, 0, x, y, cols[i], 3); p.dot(x, y, cols[i]);
        c.fillStyle = cols[i]; c.font = "bold 15px sans-serif"; c.textAlign = "center"; c.fillText(n, p.X(x * 1.14), p.Y(y * 1.14) + 5);
      });
    };
    upd();
  },
};

$$("details.graph").forEach(d => d.addEventListener("toggle", () => {
  const host = d.querySelector(".g");
  if (!d.open || host.dataset.ready) return;
  host.dataset.ready = "1";
  const g = GRAPHS[+host.dataset.i];
  KINDS[g.kind](host, g);
}));
