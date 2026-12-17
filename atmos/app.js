(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = t => 1 - Math.pow(1 - t, 3);
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------- Intro ---------------- */
  const start = () => {
    document.body.classList.add('loaded');
    $('#nav').classList.add('in');
  };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => requestAnimationFrame(start));
  setTimeout(start, 1500);

  /* ---------------- Live clocks ---------------- */
  const tick = () => {
    const d = new Date();
    const date = `${d.getDate()} ${d.toLocaleString('en-GB', { month: 'long' })}`;
    let h = d.getHours(); const ap = h >= 12 ? 'pm' : 'am'; h = h % 12 || 12;
    const p = n => String(n).padStart(2, '0');
    const time = `${p(h)}:${p(d.getMinutes())}:${p(d.getSeconds())} ${ap}`;
    $$('[data-clock="full"]').forEach(e => e.textContent = `${date} • ${time}`);
    $$('[data-clock="time"]').forEach(e => e.textContent = time);
  };
  tick(); setInterval(tick, 1000);

  /* ---------------- Starfield (fixed) ---------------- */
  const sf = $('#starfield'), sx = sf.getContext('2d');
  let stars = [], W = 0, H = 0;
  const makeStars = () => {
    W = innerWidth; H = innerHeight;
    sf.width = W * DPR; sf.height = H * DPR; sx.setTransform(DPR, 0, 0, DPR, 0, 0);
    const n = Math.round(W * H / 4200);
    stars = Array.from({ length: n }, () => {
      const big = Math.random() < .12;
      return {
        x: Math.random() * W, y: Math.random() * H * 1.6,
        r: big ? 1.4 + Math.random() * 1.8 : .4 + Math.random() * .9,
        a: big ? .25 + Math.random() * .35 : .35 + Math.random() * .6,
        z: .15 + Math.random() * .85, // parallax depth
        tw: Math.random() * Math.PI * 2, ts: .5 + Math.random() * 1.5,
        vx: (Math.random() - .5) * .04, vy: -.02 - Math.random() * .05,
        big
      };
    });
  };
  makeStars(); addEventListener('resize', makeStars);

  /* ---------------- Hero dot sphere (fixed, scroll choreographed) ---------------- */
  const sp = $('#sphere'), spx = sp.getContext('2d');
  const sizeSphere = () => { sp.width = innerWidth * DPR; sp.height = innerHeight * DPR; spx.setTransform(DPR, 0, 0, DPR, 0, 0); };
  sizeSphere(); addEventListener('resize', sizeSphere);
  const N = 1400, pts = [];
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < N; i++) {
    const y = 1 - (i / (N - 1)) * 2, rad = Math.sqrt(1 - y * y), th = golden * i;
    const j = .03;
    pts.push({ x: Math.cos(th) * rad + (Math.random() - .5) * j, y: y + (Math.random() - .5) * j, z: Math.sin(th) * rad + (Math.random() - .5) * j, s: .5 + Math.random() * 1.1, ph: Math.random() * 6.28 });
  }
  // keyframes: [scrollY in viewport units, cx (vw fraction), cy (vh fraction), radius (vh fraction), alpha]
  const KF = [
    [0, .5, .47, .36, 1],
    [2.0, .5, .5, .34, 1],
    [3.0, .22, .52, .40, 1],
    [4.0, .36, .38, .34, .55],
    [4.6, .45, .3, .3, 0]
  ];
  const sphereState = sy => {
    const v = sy / innerHeight;
    for (let i = 0; i < KF.length - 1; i++) {
      const a = KF[i], b = KF[i + 1];
      if (v <= b[0]) { const t = ease(clamp((v - a[0]) / (b[0] - a[0]), 0, 1)); return a.map((x, k) => lerp(x, b[k], t)); }
    }
    return KF[KF.length - 1];
  };

  /* ---------------- Hero wordmark scroll fade ---------------- */
  const heroMark = $('#heroMark'), heroSub = $('#heroSub');

  /* ---------------- Manifesto word-by-word reveal ---------------- */
  const mt = $('#manifestoText');
  const words = mt.textContent.trim().split(/\s+/);
  mt.innerHTML = words.map(w => `<span class="w">${w}<b>${w}</b></span>`).join('');
  const wordEls = $$('.w b', mt);
  const manifesto = $('#manifesto');

  /* ---------------- Main render loop ---------------- */
  let t0 = performance.now(), rot = 0;
  const frame = now => {
    const dt = Math.min(50, now - t0); t0 = now;
    const sy = scrollY;

    // stars
    sx.clearRect(0, 0, W, H);
    for (const s of stars) {
      s.x += s.vx * dt * .06; s.y += s.vy * dt * .06; s.tw += s.ts * dt * .001;
      let y = (s.y - sy * s.z * .15) % (H * 1.6); if (y < 0) y += H * 1.6;
      if (s.x < 0) s.x += W; if (s.x > W) s.x -= W;
      if (y > H + 4) continue;
      const a = s.a * (.65 + .35 * Math.sin(s.tw));
      if (s.big) {
        const g = sx.createRadialGradient(s.x, y, 0, s.x, y, s.r * 2.2);
        g.addColorStop(0, `rgba(95,130,255,${a})`); g.addColorStop(1, 'rgba(95,130,255,0)');
        sx.fillStyle = g; sx.beginPath(); sx.arc(s.x, y, s.r * 2.2, 0, 6.283); sx.fill();
      } else {
        sx.fillStyle = `rgba(170,190,255,${a})`; sx.beginPath(); sx.arc(s.x, y, s.r, 0, 6.283); sx.fill();
      }
    }

    // sphere
    const [, cxF, cyF, rF, alpha] = sphereState(sy);
    const vw = innerWidth, vh = innerHeight;
    spx.clearRect(0, 0, vw, vh);
    if (alpha > .01) {
      if (!reduced) rot += dt * .00012;
      const cx = cxF * vw, cy = cyF * vh, R = rF * vh;
      const cr = Math.cos(rot), sr = Math.sin(rot), tilt = .35, ct = Math.cos(tilt), st = Math.sin(tilt);
      for (const p of pts) {
        let x = p.x * cr - p.z * sr, z = p.x * sr + p.z * cr, y = p.y;
        const y2 = y * ct - z * st; z = y * st + z * ct; y = y2;
        const depth = (z + 1) / 2; // 0 back .. 1 front
        // top-front brighter, lower hemisphere fades out (as on the original)
        const vert = clamp(1 - (y + .2) * .9, .05, 1);
        const a = alpha * (.14 + 1.1 * depth * depth) * vert * (.7 + .3 * Math.sin(now * .002 + p.ph));
        if (a < .02) continue;
        const px = cx + x * R, py = cy + y * R;
        spx.fillStyle = `rgba(${150 + 80 * depth | 0},${170 + 60 * depth | 0},255,${a})`;
        const sz = p.s * (.9 + depth * 1.2); spx.fillRect(px - sz / 2, py - sz / 2, sz, sz);
      }
    }

    // hero wordmark fades & lifts as you scroll
    if (document.body.classList.contains('loaded')) {
      const h = clamp(sy / (vh * .7), 0, 1);
      heroMark.style.opacity = 1 - h;
      heroMark.style.transform = `translateY(${-h * 60}px)`;
      heroMark.style.filter = `blur(${h * 10}px)`;
      heroSub.style.opacity = 1 - h * 1.4;
    }

    // manifesto progress
    const r = manifesto.getBoundingClientRect();
    const prog = clamp((vh * .75 - r.top) / (r.height * .85), 0, 1);
    const n = wordEls.length;
    wordEls.forEach((el, i) => {
      const local = clamp(prog * (n + 4) - i, 0, 1);
      el.style.opacity = local;
      el.style.filter = `blur(${(1 - local) * 1}px)`;
    });

    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);

  /* ---------------- Split headings into words ---------------- */
  $$('.split').forEach(h => {
    let i = 0;
    h.innerHTML = h.innerHTML.split(/(<br\s*\/?>)/).map(part =>
      part.startsWith('<br') ? part : part.split(/(\s+)/).map(w => w.trim() ? `<span class="sw" style="--i:${i++}">${w}</span>` : w).join('')
    ).join('');
  });

  /* ---------------- Reveal on scroll ---------------- */
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('in');
      e.target.dispatchEvent(new CustomEvent('reveal'));
      io.unobserve(e.target);
    });
  }, { threshold: .18, rootMargin: '0px 0px -6% 0px' });
  $$('.reveal,.split,.reveal-card,.reveal-scale,.reveal-mark').forEach(el => io.observe(el));

  const onView = (el, fn, threshold = .35) => {
    const o = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { fn(); o.disconnect(); } }), { threshold });
    o.observe(el);
  };

  /* ---------------- AI chat sequence ---------------- */
  const aiCard = $('#aiCard');
  onView(aiCard, () => {
    const steps = $$('.step', aiCard);
    steps.forEach((s, i) => setTimeout(() => s.classList.add('show'), 500 + i * 900));
    // typing loop in the input
    const target = $('#typeTarget'), box = target.parentElement;
    const prompts = ['Sample question one', 'Sample question two', 'Sample question three'];
    let k = 0;
    const type = () => {
      const txt = prompts[k++ % prompts.length]; let i = 0;
      box.classList.add('typing'); target.textContent = '';
      const iv = setInterval(() => {
        target.textContent = txt.slice(0, ++i);
        if (i >= txt.length) {
          clearInterval(iv);
          setTimeout(() => { box.classList.remove('typing'); target.textContent = 'Ask a question...'; setTimeout(type, 1800); }, 1600);
        }
      }, 45);
    };
    setTimeout(type, 3600);
  }, .3);

  /* ---------------- Count-up numbers ---------------- */
  $$('[data-count]').forEach(el => {
    onView(el, () => {
      const to = parseFloat(el.dataset.count), dec = +el.dataset.dec || 0, suf = el.dataset.suffix || '';
      const t1 = performance.now(), dur = 1600;
      const step = now => {
        const t = ease(clamp((now - t1) / dur, 0, 1));
        el.textContent = (to * t).toFixed(dec) + suf;
        if (t < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, .6);
  });

  /* ---------------- Team card cursor choreography ---------------- */
  const member = $('#member'), cursor = $('#cursor'), menu = $('#ctxMenu'), plus = $('#plusBtn'), msg = $('#ctxMsg');
  const moveTo = (x, y) => cursor.style.transform = `translate(${x}px,${y}px)`;
  const teamLoop = async () => {
    const wait = ms => new Promise(r => setTimeout(r, ms));
    while (true) {
      const pr = plus.offsetLeft, pt = plus.offsetTop;
      moveTo(member.clientWidth * .55, member.clientHeight + 120); await wait(900);
      moveTo(pr + 14, pt + 14); await wait(1100);
      plus.classList.add('press'); await wait(160); plus.classList.remove('press');
      menu.classList.add('open'); await wait(500);
      moveTo(menu.offsetLeft + 98, menu.offsetTop + msg.offsetTop + 10); await wait(1000);
      msg.classList.add('hl'); await wait(1600);
      msg.classList.remove('hl'); menu.classList.remove('open'); await wait(700);
    }
  };
  moveTo(member.clientWidth * .55, member.clientHeight + 120);
  onView(member, teamLoop, .5);

  /* ---------------- Monitoring: notification + ruler ---------------- */
  const track = $('#rulerTrack');
  track.innerHTML = Array.from({ length: 60 }, () => '<i></i>').join('');
  let off = 0;
  setInterval(() => { off = (off + 18) % (18 * 30); track.style.transition = off === 0 ? 'none' : ''; track.style.transform = `translateX(${-off}px)`; }, 1000);
  const notif = $('#notif');
  onView(notif, () => {
    const cycle = () => { notif.classList.add('show'); setTimeout(() => { notif.classList.remove('show'); setTimeout(cycle, 900); }, 5200); };
    setTimeout(cycle, 600);
  }, .4);

  /* ---------------- Code scramble ---------------- */
  const pre = $('#codeScramble');
  const KW = ['Lorem', 'Ipsum', 'Dolor', 'Sit', 'Amet', 'Consectetur', 'Adipiscing', 'Elit', 'Sed Do', 'Tempor'];
  const CH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  const rnd = n => Array.from({ length: n }, () => CH[Math.random() * CH.length | 0]).join('');
  let lines = [];
  const newLine = () => {
    const r = Math.random();
    if (r < .25) return { kind: 'short', pre: rnd(2 + Math.random() * 5 | 0), kw: null, post: '' };
    const kw = KW[Math.random() * KW.length | 0];
    return { kind: 'kw', pre: rnd(Math.random() * 18 | 0), kw, post: rnd(30) };
  };
  for (let i = 0; i < 22; i++) lines.push(newLine());
  let scrT = 0;
  const renderCode = () => {
    scrT++;
    if (scrT % 6 === 0) { lines.shift(); lines.push(newLine()); }
    pre.innerHTML = lines.map((l, i) => {
      const mutate = s => s.split('').map(c => Math.random() < .12 ? CH[Math.random() * CH.length | 0] : c).join('');
      l.pre = mutate(l.pre); l.post = mutate(l.post);
      const fade = i < 4 ? ` style="opacity:${(i + 1) / 5}"` : (i > 16 ? ` style="opacity:${Math.max(.1, 1 - (i - 16) / 6)}"` : '');
      return `<span${fade}>${l.pre}${l.kw ? `<b>${l.kw}</b>` : ''}${l.post}</span>`;
    }).join('\n');
  };
  setInterval(renderCode, 90);

  /* ---------------- FAQ accordion ---------------- */
  $$('.faq-item').forEach(item => {
    $('.faq-q', item).addEventListener('click', () => {
      const open = item.classList.contains('open');
      $$('.faq-item.open').forEach(i => i.classList.remove('open'));
      if (!open) item.classList.add('open');
    });
  });

  /* ---------------- CTA chart ---------------- */
  const chart = $('.chart');
  onView(chart, () => chart.classList.add('draw'), .3);
  $$('.tabs span').forEach(t => t.addEventListener('click', () => {
    $$('.tabs span').forEach(x => x.classList.remove('on')); t.classList.add('on');
    chart.classList.remove('draw'); void chart.offsetWidth; chart.classList.add('draw');
  }));

  /* ---------------- Globe ---------------- */
  const gc = $('#globe');
  const initGlobe = async () => {
    if (!window.d3 || !window.topojson) return;
    const gW = 579, gH = 655;
    gc.width = gW * DPR; gc.height = gH * DPR;
    const g = gc.getContext('2d'); g.setTransform(DPR, 0, 0, DPR, 0, 0);
    let world;
    try { world = await (await fetch('https://cdn.jsdelivr.net/npm/world-atlas@2/land-50m.json')).json(); }
    catch { return; }
    const land = topojson.feature(world, world.objects.land);

    // land mask via equirectangular raster -> dot grid
    const mw = 720, mh = 360, mc = document.createElement('canvas'); mc.width = mw; mc.height = mh;
    const mx = mc.getContext('2d');
    const eq = d3.geoEquirectangular().scale(mw / (2 * Math.PI)).translate([mw / 2, mh / 2]);
    mx.fillStyle = '#fff'; mx.beginPath(); d3.geoPath(eq, mx)(land); mx.fill();
    const md = mx.getImageData(0, 0, mw, mh).data;
    const dots = [];
    for (let lat = -84; lat <= 84; lat += 1.6) {
      const step = 1.6 / Math.max(.2, Math.cos(lat * Math.PI / 180));
      for (let lon = -180; lon < 180; lon += step) {
        const px = Math.round((lon + 180) / 360 * (mw - 1)), py = Math.round((90 - lat) / 180 * (mh - 1));
        if (md[(py * mw + px) * 4] > 128) dots.push([lon, lat]);
      }
    }
    const hotspots = [[8.68, 50.11], [-122.4, 37.77], [121.5, 31.2], [-74, 40.7], [-87.6, 41.9]];

    const R = 280;
    const proj = d3.geoOrthographic().scale(R).translate([gW / 2, R + 46]).clipAngle(90).precision(.4);
    const path = d3.geoPath(proj, g);
    const grat = d3.geoGraticule().step([20, 20])();
    let lambda = -10;
    const draw = now => {
      if (!reduced) lambda += .045;
      proj.rotate([lambda, -22, 0]);
      g.clearRect(0, 0, gW, gH);
      const [cx, cy] = proj.translate();

      // sphere body
      const body = g.createRadialGradient(cx - 60, cy - 90, 20, cx, cy, R);
      body.addColorStop(0, 'rgba(14,22,48,.95)'); body.addColorStop(1, 'rgba(3,6,16,.95)');
      g.beginPath(); path({ type: 'Sphere' }); g.fillStyle = body; g.fill();

      // graticule
      g.beginPath(); path(grat); g.strokeStyle = 'rgba(120,150,255,.13)'; g.lineWidth = .6; g.stroke();

      // land dots
      const center = [-lambda, 22];
      g.fillStyle = 'rgba(130,160,255,.75)';
      for (const d of dots) {
        const dist = d3.geoDistance(d, center);
        if (dist > 1.5) continue;
        const p = proj(d); if (!p) continue;
        const a = Math.cos(dist);
        g.globalAlpha = .25 + .6 * a;
        g.fillRect(p[0], p[1], 1.1, 1.1);
      }
      g.globalAlpha = 1;

      // coastlines
      g.beginPath(); path(land); g.strokeStyle = 'rgba(95,130,255,.7)'; g.lineWidth = .7; g.stroke();

      // rim glow
      g.beginPath(); path({ type: 'Sphere' }); g.strokeStyle = 'rgba(110,140,255,.35)'; g.lineWidth = 1; g.stroke();

      // pulsing hotspots
      hotspots.forEach((h, i) => {
        if (d3.geoDistance(h, center) > 1.45) return;
        const p = proj(h); const ph = ((now / 1600) + i * .27) % 1;
        g.beginPath(); g.arc(p[0], p[1], 2.4, 0, 6.283); g.fillStyle = '#a9c0ff'; g.fill();
        g.beginPath(); g.arc(p[0], p[1], 3 + ph * 12, 0, 6.283); g.strokeStyle = `rgba(125,160,255,${(1 - ph) * .8})`; g.lineWidth = 1; g.stroke();
      });

      // fade the lower part of the globe into the background
      g.globalCompositeOperation = 'destination-out';
      const fade = g.createLinearGradient(0, cy, 0, cy + R);
      fade.addColorStop(0, 'rgba(0,0,0,0)'); fade.addColorStop(1, 'rgba(0,0,0,1)');
      g.fillStyle = fade; g.fillRect(0, cy, gW, gH - cy);
      g.globalCompositeOperation = 'source-over';

      requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  };
  onView(gc, initGlobe, .05);
})();
