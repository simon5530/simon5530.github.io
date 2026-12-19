/* Shared portfolio + RallyPaw homepage pageview counter. No cookies, local storage or third-party JavaScript. */
(() => {
  'use strict';
  const script = document.currentScript;
  const output = document.getElementById('portfolio-view-count');
  if (!script || !output) return;
  const site = script.dataset.counterSite || '';
  const unavailable = document.documentElement.lang === 'en' ? 'Unavailable' : '暫時無法取得';
  if (!/^[a-z0-9][a-z0-9-]{0,49}$/.test(site)) {
    output.textContent = unavailable;
    return;
  }
  // Only the four authorized homepages; no preview, child-page, frame or automated requests.
  if (location.hostname !== 'simon5530.github.io' ||
      !['/', '/en/', '/rallypaw/', '/rallypaw/zh-Hant/'].includes(location.pathname) || window.self !== window.top || navigator.webdriver) {
    output.textContent = document.documentElement.lang === 'en' ? 'Preview — not counted' : '預覽不計數';
    return;
  }
  const base = 'https://' + site + '.goatcounter.com';
  const path = '/portfolio-home'; // Keep the existing shared bucket and historical total; four homepages only.
  const showCount = async () => {
    try {
      const response = await fetch(base + '/counter/' + encodeURIComponent(path) + '.json', {
        credentials: 'omit', referrerPolicy: 'no-referrer', signal: AbortSignal.timeout(8000)
      });
      if (!response.ok && response.status !== 404) throw new Error('Counter unavailable');
      const data = await response.json();
      if (response.status === 404 && data.count !== '0') throw new Error('Unknown counter');
      if (typeof data.count !== 'string' || !/^[0-9][0-9, .\u00a0\u202f]*$/.test(data.count)) throw new Error('Invalid count');
      output.textContent = data.count; // Never interpret service content as HTML.
    } catch (_) { output.textContent = unavailable; }
  };
  const start = () => {
    showCount();
    if (navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;
    // No cookies, storage, referrer, query parameters, screen dimensions or page titles.
    // ns=1 requests pageviews without session deduplication; not unique-person counts.
    const url = base + '/count?' + new URLSearchParams({p: path, t: 'Portfolio + RallyPaw homepages', ns: '1', rnd: String(Math.random())});
    fetch(url, {mode: 'no-cors', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true}).catch(() => {});
  };
  if (document.visibilityState === 'prerender' || document.visibilityState === 'hidden') {
    const visible = () => {
      if (document.visibilityState !== 'visible') return;
      document.removeEventListener('visibilitychange', visible);
      start();
    };
    document.addEventListener('visibilitychange', visible);
  } else start();
})();
