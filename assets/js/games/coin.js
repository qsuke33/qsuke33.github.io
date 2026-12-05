(function () {
  var cv = document.getElementById('cv'), ctx = cv.getContext('2d');
  var W = cv.width, H = cv.height;
  var ov = document.getElementById('ov'), $score = document.getElementById('score'), $life = document.getElementById('life');
  var KINDS = [
    { v: 10, r: 13, c: '#b87333', p: 0.40 }, { v: 50, r: 14, c: '#d9b44a', p: 0.25 },
    { v: 100, r: 15, c: '#c0c4c8', p: 0.17 }, { v: 500, r: 17, c: '#e0b000', p: 0.04 },
    { bomb: true, r: 16, p: 0.14 }
  ];
  var st, keys = {}, raf = 0, last = 0;
  function showBest() {
    var b = GameBest.get('coin');
    document.getElementById('ov-best').textContent = b === null ? '' : 'ベスト記録：' + b.toLocaleString() + '円';
  }
  function reset() {
    st = { x: W / 2, score: 0, life: 3, items: [], t: 0, spawn: 0, pops: [], hurt: 0, running: true };
    $score.textContent = '0'; $life.textContent = '❤️❤️❤️';
  }
  function pick() {
    var r = Math.random(), a = 0;
    // 時間がたつと爆弾が少し増える
    var bombBoost = Math.min(0.12, st.t / 600);
    for (var i = 0; i < KINDS.length; i++) {
      a += KINDS[i].p + (KINDS[i].bomb ? bombBoost : (i === 0 ? -bombBoost : 0));
      if (r < a) return KINDS[i];
    }
    return KINDS[0];
  }
  function spawn() {
    var k = pick();
    st.items.push({ k: k, x: 20 + Math.random() * (W - 40), y: -20, vy: 120 + Math.random() * 60 + st.t * 3 });
  }
  function step(dt) {
    st.t += dt;
    if (keys.ArrowLeft) st.x -= 320 * dt;
    if (keys.ArrowRight) st.x += 320 * dt;
    st.x = Math.max(32, Math.min(W - 32, st.x));
    st.spawn -= dt;
    if (st.spawn <= 0) { spawn(); st.spawn = Math.max(0.28, 0.85 - st.t * 0.01); }
    var py = H - 40;
    for (var i = st.items.length - 1; i >= 0; i--) {
      var it = st.items[i];
      it.y += it.vy * dt;
      if (it.y > py - 18 - it.k.r && it.y < py + 14 && Math.abs(it.x - st.x) < 30 + it.k.r * 0.5) {
        st.items.splice(i, 1);
        if (it.k.bomb) {
          st.life--; st.hurt = 0.4;
          $life.textContent = '❤️❤️❤️'.slice(0, st.life * 2) + '🖤🖤🖤'.slice(0, (3 - st.life) * 2);
          st.pops.push({ x: it.x, y: py - 30, s: 'ムダづかい!', c: '#b3261e', t: 0.8 });
          if (st.life <= 0) return over();
        } else {
          st.score += it.k.v; $score.textContent = st.score.toLocaleString();
          st.pops.push({ x: it.x, y: py - 30, s: '+' + it.k.v, c: '#1f8a6d', t: 0.6 });
        }
      } else if (it.y > H + 30) st.items.splice(i, 1);
    }
    for (var j = st.pops.length - 1; j >= 0; j--) { st.pops[j].t -= dt; st.pops[j].y -= 40 * dt; if (st.pops[j].t <= 0) st.pops.splice(j, 1); }
    if (st.hurt > 0) st.hurt -= dt;
  }
  function coin(x, y, k) {
    ctx.beginPath(); ctx.arc(x, y, k.r, 0, Math.PI * 2); ctx.fillStyle = k.c; ctx.fill();
    ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.stroke();
    ctx.fillStyle = k.v === 100 ? '#444' : '#fff'; ctx.font = 'bold ' + (k.v >= 100 ? 10 : 11) + 'px sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(k.v, x, y + 1);
  }
  function bomb(x, y) {
    ctx.beginPath(); ctx.arc(x, y + 2, 14, 0, Math.PI * 2); ctx.fillStyle = '#2b2b2b'; ctx.fill();
    ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x + 6, y - 9); ctx.quadraticCurveTo(x + 12, y - 18, x + 16, y - 14); ctx.stroke();
    ctx.fillStyle = '#ff7a00'; ctx.beginPath(); ctx.arc(x + 16, y - 14, 3.5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('¥', x, y + 3);
  }
  function draw() {
    ctx.fillStyle = st && st.hurt > 0 ? '#fbe9e7' : '#fdfcf8'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#efe9da'; ctx.fillRect(0, H - 14, W, 14);
    if (!st) return;
    st.items.forEach(function (it) { it.k.bomb ? bomb(it.x, it.y) : coin(it.x, it.y, it.k); });
    // 財布
    var x = st.x, y = H - 40;
    ctx.fillStyle = '#2f6f5e'; roundRect(x - 32, y - 16, 64, 34, 8); ctx.fill();
    ctx.fillStyle = '#245a4c'; roundRect(x - 32, y - 16, 64, 12, 6); ctx.fill();
    ctx.fillStyle = '#e0b000'; ctx.beginPath(); ctx.arc(x + 20, y + 4, 5, 0, Math.PI * 2); ctx.fill();
    st.pops.forEach(function (p) {
      ctx.globalAlpha = Math.max(0, Math.min(1, p.t * 2)); ctx.fillStyle = p.c; ctx.font = 'bold 16px sans-serif'; ctx.textAlign = 'center'; ctx.fillText(p.s, p.x, p.y); ctx.globalAlpha = 1;
    });
  }
  function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  function loop(ts) {
    var dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
    if (st.running) { step(dt); draw(); }
    if (st.running) raf = requestAnimationFrame(loop);
  }
  function over() {
    st.running = false; draw();
    var nb = GameBest.put('coin', st.score);
    document.getElementById('ov-title').textContent = '貯金 ' + st.score.toLocaleString() + '円';
    document.getElementById('ov-msg').innerHTML = nb && st.score > 0 ? '<span class="game-new">ベスト記録を更新！</span>' : 'ムダづかいに3回当たりました';
    showBest(); document.getElementById('start').textContent = 'もう一度';
    ov.hidden = false;
  }
  function start() { ov.hidden = true; reset(); last = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); }
  function moveTo(clientX) {
    if (!st || !st.running) return;
    var r = cv.getBoundingClientRect(); st.x = (clientX - r.left) * (W / r.width);
  }
  cv.addEventListener('pointerdown', function (e) { moveTo(e.clientX); });
  cv.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse' || e.buttons || e.pressure) moveTo(e.clientX); });
  document.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { keys[e.key] = true; if (st && st.running) e.preventDefault(); } });
  document.addEventListener('keyup', function (e) { keys[e.key] = false; });
  document.getElementById('start').addEventListener('click', start);
  showBest(); draw();
})();
