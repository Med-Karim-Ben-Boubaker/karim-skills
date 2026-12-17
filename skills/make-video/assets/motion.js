/* motion.js: a small motion grammar on one GSAP timeline, for HyperFrames explainers.
 *
 * Everything is scheduled up front on one paused timeline, so any frame renders on its own (seekable).
 * Geometry comes from layout (offsetLeft/Top/Width/Height), never from getBoundingClientRect, so GSAP
 * transforms applied while building the timeline cannot skew later measurements.
 *
 * Stage: <div id="cam"><div id="bg"></div><div id="world"> ...absolute elements... </div></div>
 *   #world is the camera's subject (transform-origin 0 0); #bg drifts with parallax.
 *
 *   const M = Motion(tl);
 *   M.cam(t, '#card', {fit:.8, dur:1.2})   glide the camera to frame an element ('home' = whole stage)
 *   M.blurIn(sel, t)                        element arrives from an 8px blur (no slide)
 *   M.words(sel, t)                         words arrive one by one from a blur
 *   M.pop(sel, t)                           springs in from 60% scale (position/size may overshoot)
 *   M.type(sel, t, cps)                     types the element's own text
 *   M.become(from, to, t, dur)              `from` morphs into `to` (to is laid out where it ends)
 *   M.fly(sel, t, target, {dur, arc, fill, rot, scale})  moves an element onto another element or {x,y}
 *   M.count(sel, t, from, to, dur, fmt)     counter
 *   M.grow(sel, t, dur, axis)               bar grows from its base
 *   M.draw(pathSel, t, dur)                 SVG stroke draws on
 *   M.ring(sel, t, {color, shape})          a ring draws on around an element: the emphasis mark
 *                                           (a rounded box around tall bordered cards; shape "rect"|"ellipse" forces)
 *   M.flow(pathSel, t, {n, dur, repeat})    dots travel along an arrow at constant speed
 *   M.out(sel, t)                           leaves with a short blur-out (40% of an entrance)
 * Off by default (decorative motion lowers learning: coherence principle, see motion-craft.md):
 *   M.shimmer(sel, t)   M.glow(sel, t, color)   M.ambient(dur, n)  — only when the user asks for atmosphere
 */
(function () {
  function lay(el) {
    let x = 0, y = 0, n = el;
    const world = document.getElementById("world");
    if (!(el instanceof HTMLElement)) {
      // SVG has no offset*: an outer <svg> is placed by style left/top; an inner shape by its bbox.
      if (el.ownerSVGElement) {
        const o = lay(el.ownerSVGElement), b = el.getBBox();
        return { x: o.x + b.x, y: o.y + b.y, w: b.width, h: b.height, cx: o.x + b.x + b.width / 2, cy: o.y + b.y + b.height / 2 };
      }
      const p = el.parentElement === world ? { x: 0, y: 0 } : lay(el.parentElement);
      x = p.x + (parseFloat(el.style.left) || 0); y = p.y + (parseFloat(el.style.top) || 0);
      const w = el.width.baseVal.value, h = el.height.baseVal.value;
      return { x, y, w, h, cx: x + w / 2, cy: y + h / 2 };
    }
    while (n && n !== world) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
    return { x, y, w: el.offsetWidth, h: el.offsetHeight, cx: x + el.offsetWidth / 2, cy: y + el.offsetHeight / 2 };
  }
  const $ = (s) => (typeof s === "string" ? document.querySelector(s) : s);
  const $$ = (s) => (typeof s === "string" ? [...document.querySelectorAll(s)] : Array.isArray(s) ? s.flatMap((x) => $$(x)) : [s]);

  function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

  window.Motion = function (tl, opts = {}) {
    const W = opts.width || 1920, H = opts.height || 1080;
    const off = new Map(); // element -> {x, y, s} current scheduled transform, for chained flies
    const st = (el) => off.get(el) || { x: 0, y: 0, s: 1 };
    const M = {};

    M.cam = (t, target, o = {}) => {
      // fit is capped at 0.9: the target always keeps a title-safe margin (SMPTE 90 %), drift included
      const fit = Math.min(o.fit ?? 0.82, 0.9), dur = o.dur ?? 1.2;
      let s = 1, x = 0, y = 0;
      if (target !== "home") {
        const r = typeof target === "object" && "w" in target ? target : lay($(target));
        s = Math.min((W * fit) / r.w, (H * fit) / r.h, o.max ?? 3);
        x = W / 2 - s * (r.x + r.w / 2) + (o.dx || 0);
        y = H / 2 - s * (r.y + r.h / 2) + (o.dy || 0);
      }
      tl.to("#world", { x, y, scale: s, duration: dur, ease: o.ease || "power2.inOut" }, t);
      tl.to("#bg", { x: x * 0.25, y: y * 0.25, scale: 1 + (s - 1) * 0.25, duration: dur, ease: o.ease || "power2.inOut" }, t);
    };

    M.blurIn = (sel, t, o = {}) =>
      tl.fromTo(sel, { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: o.dur ?? 0.35, ease: "expo.out", stagger: o.stagger ?? 0.06 }, t);

    M.pop = (sel, t, o = {}) =>
      tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: o.dur ?? 0.55, ease: "back.out(1.6)", stagger: o.stagger ?? 0.05 }, t);

    M.out = (sel, t, o = {}) =>
      tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: o.dur ?? 0.2, ease: "power3.in", stagger: o.stagger ?? 0 }, t);

    // Wraps each word (or char) of the element's text nodes in a span. Child elements (a highlighted
    // phrase) are split inside, so their ids survive.
    function split(el, unit) {
      if (el.dataset.split) return [...el.querySelectorAll(".u")];
      const out = [];
      const walk = (node) => {
        for (const child of [...node.childNodes]) {
          if (child.nodeType === 1) { walk(child); continue; }
          if (child.nodeType !== 3) continue;
          const frag = document.createDocumentFragment();
          for (const p of child.textContent.split(/(\s+)/)) {
            if (!p) continue;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); continue; }
            const w = document.createElement("span");
            w.style.display = "inline-block";
            w.style.whiteSpace = "pre";
            if (unit === "char") {
              // chars stay inside their word's box, so lines only break between words
              for (const c of p) {
                const sp = document.createElement("span");
                sp.className = "u";
                sp.textContent = c;
                w.appendChild(sp);
                out.push(sp);
              }
            } else {
              w.className = "u";
              w.textContent = p;
              out.push(w);
            }
            frag.appendChild(w);
          }
          child.replaceWith(frag);
        }
      };
      walk(el);
      el.dataset.split = unit;
      return out;
    }

    M.words = (sel, t, o = {}) => {
      for (const el of $$(sel)) {
        const w = split(el, "word");
        tl.set(el, { opacity: 1 }, t);
        tl.fromTo(w, { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power2.out", stagger: o.stagger ?? 0.07 }, t);
      }
    };

    M.type = (sel, t, cps = 38) => {
      for (const el of $$(sel)) {
        const c = split(el, "char");
        tl.set(el, { opacity: 1 }, t);
        tl.fromTo(c, { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: 1 / cps, ease: "none" }, t);
      }
    };

    M.fly = (sel, t, target, o = {}) => {
      for (const el of $$(sel)) {
        const a = lay(el), cur = st(el);
        const b = typeof target === "object" && "x" in target && !("nodeType" in target) ? { cx: target.x, cy: target.y, w: a.w } : lay($(target));
        const s = o.fill ? b.w / a.w : o.scale ?? cur.s;
        const nx = b.cx - a.cx + (o.dx || 0), ny = b.cy - a.cy + (o.dy || 0);
        const vars = { x: nx, y: ny, scale: s, rotation: o.rot ?? 0, duration: o.dur ?? 0.9, ease: o.ease || "power3.inOut" };
        if (o.arc) {
          const mx = (cur.x + nx) / 2, my = Math.min(cur.y, ny) - o.arc;
          vars.motionPath = { path: [{ x: cur.x, y: cur.y }, { x: mx, y: my }, { x: nx, y: ny }], curviness: 1.2 };
          delete vars.x; delete vars.y;
        }
        tl.to(el, vars, t);
        off.set(el, { x: nx, y: ny, s });
      }
    };

    M.become = (from, to, t, dur = 0.8) => {
      const f = $(from), g = $(to), a = lay(f), b = lay(g), cf = st(f);
      const ax = a.cx + cf.x, ay = a.cy + cf.y, aw = a.w * cf.s, ah = a.h * cf.s;
      // no blur: a blurred outline reads as an off-palette glow and leaves ghost copies (QC pass 1)
      // the old shape is gone (first 35 %) before the new one shows (from 30 %): crossfading two texts
      // in one place superimposes them, e.g. a title read through another title (QC pass 2)
      tl.fromTo(g, { x: ax - b.cx, y: ay - b.cy, scaleX: aw / b.w, scaleY: ah / b.h },
        { x: 0, y: 0, scaleX: 1, scaleY: 1, duration: dur, ease: "power3.inOut", immediateRender: false }, t);
      tl.set(g, { opacity: 0 }, 0);
      tl.to(g, { opacity: 1, duration: dur * 0.7, ease: "power2.out" }, t + dur * 0.3);
      tl.to(f, { x: b.cx - a.cx, y: b.cy - a.cy, scaleX: b.w / a.w, scaleY: b.h / a.h, duration: dur * 0.6, ease: "power3.in" }, t);
      tl.to(f, { opacity: 0, duration: dur * 0.35, ease: "power2.out" }, t);
      off.set(g, { x: 0, y: 0, s: 1 });
    };

    M.count = (sel, t, from, to, dur = 1, fmt = (v) => Math.round(v)) => {
      const el = $(sel), o = { v: from };
      tl.to(o, { v: to, duration: dur, ease: "power2.out", onUpdate: () => (el.textContent = fmt(o.v)) }, t);
      tl.set(el, { textContent: fmt(from) }, 0);
    };

    M.grow = (sel, t, dur = 0.7, axis = "y") =>
      tl.fromTo(sel, axis === "y" ? { scaleY: 0, transformOrigin: "50% 100%" } : { scaleX: 0, transformOrigin: "0% 50%" },
        { scaleY: 1, scaleX: 1, duration: dur, ease: "expo.out", stagger: 0.08 }, t);

    M.draw = (sel, t, dur = 0.8) => {
      for (const p of $$(sel)) {
        const len = p.getTotalLength();
        p.style.strokeDasharray = len;
        tl.set(p, { opacity: 0 }, 0);
        tl.set(p, { opacity: 1 }, t);
        tl.fromTo(p, { strokeDashoffset: len }, { strokeDashoffset: 0, duration: dur, ease: "power2.inOut", immediateRender: false }, t);
      }
    };

    M.shimmer = (sel, t, dur = 0.9) => {
      for (const el of $$(sel)) {
        let sh = el.querySelector(":scope > .shine");
        if (!sh) {
          sh = document.createElement("div");
          sh.className = "shine";
          sh.setAttribute("data-layout-ignore", "");
          if (getComputedStyle(el).position === "static") el.style.position = "relative";
          el.style.overflow = "hidden";
          el.appendChild(sh);
        }
        tl.fromTo(sh, { xPercent: -120, opacity: 1 }, { xPercent: 220, duration: dur, ease: "power2.inOut" }, t);
      }
    };

    M.glow = (sel, t, color = "rgba(255,200,90,.65)") =>
      tl.fromTo(sel, { boxShadow: `0 0 0px 0px ${color}` }, { boxShadow: `0 0 48px 10px ${color}`, duration: 0.45, yoyo: true, repeat: 1, ease: "sine.inOut" }, t);

    M.ambient = (dur, n = 46, seed = 7) => {
      const bg = $("#bg"), r = rng(seed);
      for (let i = 0; i < n; i++) {
        const d = document.createElement("div");
        const size = 2 + r() * 5, depth = 0.3 + r() * 0.7;
        d.className = "mote";
        Object.assign(d.style, { left: r() * 2200 - 140 + "px", top: r() * 1300 - 110 + "px", width: size + "px", height: size + "px", opacity: (0.15 + r() * 0.35) * depth });
        bg.appendChild(d);
        tl.fromTo(d, { x: 0, y: 0 }, { x: (r() - 0.5) * 160 * depth, y: -(30 + r() * 120) * depth, duration: dur, ease: "none" }, 0);
      }
      for (const g of bg.querySelectorAll(".glowblob")) {
        tl.fromTo(g, { x: 0, y: 0 }, { x: (r() - 0.5) * 260, y: (r() - 0.5) * 160, duration: dur, ease: "sine.inOut" }, 0);
      }
    };

    // Emphasis: a hand-drawn ring draws on around an element (design system: never a glow).
    // The ring is placed where the element is at time t (its scheduled fly offset and scale included),
    // is invisible until t, and fades out after o.hold seconds (Infinity keeps it).
    M.ring = (sel, t, o = {}) => {
      const el = $(sel), l = lay(el), c = st(el), pad = o.pad ?? 24, NS = "http://www.w3.org/2000/svg";
      const r = { w: l.w * c.s, h: l.h * c.s, x: l.cx + c.x - (l.w * c.s) / 2, y: l.cy + c.y - (l.h * c.s) / 2 };
      const svg = document.createElementNS(NS, "svg");
      const w = r.w + pad * 2, h = r.h + pad * 2;
      svg.setAttribute("width", w); svg.setAttribute("height", h);
      svg.setAttribute("data-layout-ignore", "");
      Object.assign(svg.style, { position: "absolute", left: r.x - pad + "px", top: r.y - pad + "px", overflow: "visible", pointerEvents: "none" });
      tl.set(svg, { opacity: 0 }, 0);
      tl.set(svg, { opacity: 1 }, t);
      const hold = o.hold ?? 2.5;
      if (hold !== Infinity) tl.to(svg, { opacity: 0, duration: 0.3, ease: "power3.in" }, t + (o.dur ?? 0.6) + hold);
      // A tall bordered box (a card) gets a rounded rectangle: an ellipse inside its bounding box
      // cuts across the card's corners, heading and text (QC pass 2: the rubric card).
      const box = o.shape ? o.shape === "rect" : parseFloat(getComputedStyle(el).borderTopWidth) > 0 && r.h > 150;
      const e = document.createElementNS(NS, box ? "rect" : "ellipse");
      if (box) { e.setAttribute("x", 0); e.setAttribute("y", 0); e.setAttribute("width", w); e.setAttribute("height", h); e.setAttribute("rx", 22); }
      else { e.setAttribute("cx", w / 2); e.setAttribute("cy", h / 2); e.setAttribute("rx", w / 2); e.setAttribute("ry", h / 2); }
      Object.assign(e.style, { fill: "none", stroke: o.color || "var(--coral, #FE6F73)", strokeWidth: o.width ?? 4, strokeLinecap: "round" });
      svg.appendChild(e);
      document.getElementById("world").appendChild(svg);
      const len = (box ? 2 * (w + h) : Math.PI * (w + h) / 2) * 1.05;
      e.style.strokeDasharray = len;
      tl.fromTo(e, { strokeDashoffset: len }, { strokeDashoffset: 0, duration: o.dur ?? 0.6, ease: "power2.out" }, t);
      return svg;
    };

    // Flow: n dots travel along an SVG path at constant speed (linear is right for flow).
    M.flow = (pathSel, t, o = {}) => {
      const p = $(pathSel), NS = "http://www.w3.org/2000/svg", n = o.n ?? 3, dur = o.dur ?? 1.2;
      for (let i = 0; i < n; i++) {
        const c = document.createElementNS(NS, "circle");
        c.setAttribute("r", o.r ?? 6);
        c.style.fill = o.color || getComputedStyle(p).stroke;
        c.setAttribute("data-layout-ignore", "");
        p.parentNode.appendChild(c);
        tl.set(c, { opacity: 0 }, 0);
        tl.fromTo(c, { opacity: 1, motionPath: { path: p, align: p, alignOrigin: [0.5, 0.5], start: 0, end: 0 } },
          { motionPath: { path: p, align: p, alignOrigin: [0.5, 0.5], start: 0, end: 1 }, duration: dur, ease: "none", repeat: o.repeat ?? 0, immediateRender: false }, t + i * (o.gap ?? dur / n));
        tl.set(c, { opacity: 0 }, t + i * (o.gap ?? dur / n) + dur * ((o.repeat ?? 0) + 1));
      }
    };

    // Slow push: the whole frame pushes in and eases back by `amt` every `every` seconds (documentary
    // "slow push"). It runs on #cam, so it composes with M.cam on #world. Keeps holds alive without
    // adding decorative objects; it is not a substitute for one action per line.
    M.drift = (dur, every = 8, amt = 0.015) => {
      // ends at scale 1, so the last frame of one part matches the first frame of the next
      for (let t = 0, i = 0; t < dur; t += every, i++) {
        const last = t + every >= dur;
        tl.to("#cam", { scale: last || i % 2 ? 1 : 1 + amt, transformOrigin: "50% 50%", duration: Math.min(every, dur - t), ease: "sine.inOut" }, t);
      }
    };

    M.lay = (sel) => lay($(sel));
    return M;
  };
})();
