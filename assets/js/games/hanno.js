(function () {
  var pad = document.getElementById('pad'), $r = document.getElementById('round'), $a = document.getElementById('avg');
  var state = 'idle', times = [], goAt = 0, tm = 0;
  function bestText() { var b = GameBest.get('hanno'); return b === null ? '' : 'ベスト記録（5回平均）：' + b + 'ミリ秒'; }
  function set(cls, html) { pad.className = 'hanno-pad ' + cls; pad.innerHTML = html; }
  function avg() { return Math.round(times.reduce(function (s, x) { return s + x; }, 0) / times.length); }
  function wait() {
    state = 'wait'; set('wait', '<span>緑になったらタップ…</span>');
    tm = setTimeout(function () { state = 'go'; goAt = performance.now(); set('go', '<span class="ms">今！</span>'); }, 1200 + Math.random() * 2500);
  }
  function hit() {
    if (state === 'idle' || state === 'result') {
      if (state === 'idle' || times.length >= 5) { times = []; $r.textContent = '0'; $a.textContent = '—'; }
      wait();
    } else if (state === 'wait') {
      clearTimeout(tm); state = 'result'; set('idle', '<span>フライング！</span><small>タップしてやり直し</small>');
    } else if (state === 'go') {
      var ms = Math.round(performance.now() - goAt); times.push(ms); state = 'result';
      $r.textContent = times.length; $a.textContent = avg() + 'ms';
      if (times.length < 5) set('idle', '<span class="ms">' + ms + 'ms</span><small>タップして次へ</small>');
      else {
        var a = avg(), nb = GameBest.put('hanno', a, true);
        set('idle', '<span>平均</span><span class="ms">' + a + 'ms</span>' + (nb ? '<small class="game-new" style="color:#ffd27a">ベスト記録を更新！</small>' : '') + '<small>' + bestText() + '</small><small>タップしてもう一度</small>');
      }
    }
  }
  pad.addEventListener('pointerdown', function (e) { e.preventDefault(); hit(); });
  document.addEventListener('keydown', function (e) { if (e.code === 'Space' || e.key === 'Enter') { e.preventDefault(); hit(); } });
  document.getElementById('best').textContent = bestText();
})();
