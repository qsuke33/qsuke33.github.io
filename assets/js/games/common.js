/* ゲーム共通：ベスト記録（この端末の localStorage のみ） */
window.GameBest = {
  get: function (k) { try { var v = localStorage.getItem('game-best-' + k); return v === null ? null : Number(v); } catch (e) { return null; } },
  // lower=true なら小さいほど良い記録。更新したら true を返す
  put: function (k, v, lower) {
    var b = this.get(k);
    var better = b === null || (lower ? v < b : v > b);
    if (better) { try { localStorage.setItem('game-best-' + k, String(v)); } catch (e) {} }
    return better;
  }
};
