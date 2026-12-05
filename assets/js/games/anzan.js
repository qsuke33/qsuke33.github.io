(function () {
  var $q = document.getElementById('q'), $in = document.getElementById('in'), $t = document.getElementById('time'), $s = document.getElementById('score'), ov = document.getElementById('ov');
  var ans, input = '', score = 0, miss = 0, end = 0, timer = 0, running = false;
  function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function showBest() { var b = GameBest.get('anzan'); document.getElementById('ov-best').textContent = b === null ? '' : 'ベスト記録：' + b + '問'; }
  function next() {
    var lv = Math.min(4, Math.floor(score / 5)), op = rnd(0, lv === 0 ? 1 : 2), a, b;
    var max = [9, 20, 50, 99, 199][lv];
    if (op === 2) { a = rnd(2, [5, 9, 9, 12, 19][lv]); b = rnd(2, 9); ans = a * b; $q.textContent = a + ' × ' + b; }
    else { a = rnd(1, max); b = rnd(1, max); if (op === 1 && b > a) { var t = a; a = b; b = t; }
      ans = op === 0 ? a + b : a - b; $q.textContent = a + (op === 0 ? ' ＋ ' : ' − ') + b; }
    input = ''; render();
  }
  function render() { $in.textContent = input; $in.classList.remove('ng'); }
  function key(k) {
    if (!running) return;
    if (k === 'del') { input = input.slice(0, -1); render(); }
    else if (k === 'ok') {
      if (input === '') return;
      if (Number(input) === ans) { score++; $s.textContent = score; next(); }
      else { miss++; $in.classList.add('ng'); input = ''; setTimeout(render, 250); }
    } else if (input.length < 4) {
      input += k; render();
      if (String(ans).length === input.length && Number(input) === ans) key('ok'); // 正解なら自動で次へ
    }
  }
  function tick() {
    var left = Math.max(0, Math.ceil((end - Date.now()) / 1000)); $t.textContent = left;
    if (left <= 0) finish();
  }
  function finish() {
    running = false; clearInterval(timer);
    var nb = GameBest.put('anzan', score);
    document.getElementById('ov-title').textContent = '正解 ' + score + '問';
    document.getElementById('ov-msg').innerHTML = (nb && score > 0 ? '<span class="game-new">ベスト記録を更新！</span> ' : '') + '（まちがい ' + miss + '回）';
    showBest(); document.getElementById('start').textContent = 'もう一度'; ov.hidden = false;
  }
  function start() {
    score = 0; miss = 0; $s.textContent = '0'; running = true; ov.hidden = true;
    end = Date.now() + 60000; $t.textContent = '60'; clearInterval(timer); timer = setInterval(tick, 200); next();
  }
  document.getElementById('pad').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; key(b.dataset.k || b.textContent);
  });
  document.addEventListener('keydown', function (e) {
    if (!running) return;
    if (/^[0-9]$/.test(e.key)) key(e.key);
    else if (e.key === 'Backspace') { key('del'); e.preventDefault(); }
    else if (e.key === 'Enter') key('ok');
  });
  document.getElementById('start').addEventListener('click', start);
  showBest();
})();
