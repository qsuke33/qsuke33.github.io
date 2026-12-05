(function () {
  var grid = document.getElementById('grid'), $n = document.getElementById('next'), $t = document.getElementById('time'), ov = document.getElementById('ov');
  var nextN = 1, t0 = 0, pen = 0, raf = 0, running = false;
  function showBest() { var b = GameBest.get('touch'); document.getElementById('ov-best').textContent = b === null ? '' : 'ベスト記録：' + b.toFixed(2) + '秒'; }
  function build(shuffle) {
    var a = []; for (var i = 1; i <= 25; i++) a.push(i);
    if (shuffle) for (var j = a.length - 1; j > 0; j--) { var k = Math.floor(Math.random() * (j + 1)), t = a[j]; a[j] = a[k]; a[k] = t; }
    grid.innerHTML = a.map(function (n) { return '<button type="button" data-n="' + n + '">' + n + '</button>'; }).join('');
  }
  function elapsed() { return (performance.now() - t0) / 1000 + pen; }
  function loop() { $t.textContent = elapsed().toFixed(2); if (running) raf = requestAnimationFrame(loop); }
  grid.addEventListener('pointerdown', function (e) {
    var b = e.target.closest('button'); if (!b || !running) return; e.preventDefault();
    if (Number(b.dataset.n) === nextN) {
      b.classList.add('done'); nextN++; $n.textContent = nextN > 25 ? '—' : nextN;
      if (nextN > 25) finish();
    } else if (!b.classList.contains('done')) {
      pen += 1; b.classList.remove('miss'); void b.offsetWidth; b.classList.add('miss');
    }
  });
  function finish() {
    running = false; cancelAnimationFrame(raf);
    var sec = Math.round(elapsed() * 100) / 100; $t.textContent = sec.toFixed(2);
    var nb = GameBest.put('touch', sec, true);
    document.getElementById('ov-title').textContent = sec.toFixed(2) + '秒';
    document.getElementById('ov-msg').innerHTML = (nb ? '<span class="game-new">ベスト記録を更新！</span> ' : '') + (pen ? '（ペナルティ +' + pen + '秒）' : 'ノーミス！');
    showBest(); document.getElementById('start').textContent = 'もう一度'; ov.hidden = false;
  }
  function start() {
    build(true); nextN = 1; pen = 0; $n.textContent = '1'; ov.hidden = true; running = true;
    t0 = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(loop);
  }
  document.getElementById('start').addEventListener('click', start);
  build(false); showBest();
})();
