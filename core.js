// チェック状態を localStorage に保存し、進捗を [data-done]/[data-total]/[data-pct] と --pct に配る。各案共通
(function () {
  const K = 'kakutei-guide-v1:' + location.pathname.split('/').pop();
  const st = JSON.parse(localStorage.getItem(K) || '{}');
  const all = () => [...document.querySelectorAll('input[data-k]')];
  function sync() {
    const a = all(), d = a.filter(x => x.checked).length, p = a.length ? Math.round(d / a.length * 100) : 0;
    document.documentElement.style.setProperty('--pct', p + '%');
    document.querySelectorAll('[data-done]').forEach(e => e.textContent = d);
    document.querySelectorAll('[data-total]').forEach(e => e.textContent = a.length);
    document.querySelectorAll('[data-pct]').forEach(e => e.textContent = p);
    document.querySelectorAll('[data-group]').forEach(g => {
      const i = [...g.querySelectorAll('input[data-k]')], n = i.filter(x => x.checked).length;
      g.querySelectorAll('[data-gdone]').forEach(e => e.textContent = n);
      g.querySelectorAll('[data-gtotal]').forEach(e => e.textContent = i.length);
      g.dataset.complete = n === i.length;
    });
    a.forEach(x => x.closest('[data-item]') && (x.closest('[data-item]').dataset.checked = x.checked));
    document.dispatchEvent(new CustomEvent('progress', { detail: { d, n: a.length, p } }));
  }
  window.GuideInit = function () {
    all().forEach(x => { x.checked = !!st[x.dataset.k]; x.addEventListener('change', () => { st[x.dataset.k] = x.checked; localStorage.setItem(K, JSON.stringify(st)); sync(); }); });
    sync();
  };
  // 期限までの残り日数（日本時間の日付で数える）
  window.daysTo = s => Math.ceil((new Date(s + 'T00:00:00+09:00') - Date.now()) / 864e5);
  window.esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
})();
