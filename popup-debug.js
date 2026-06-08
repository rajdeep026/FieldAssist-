// #region agent log
(function () {
  var ENDPOINT = 'http://127.0.0.1:7467/ingest/f317a748-4757-4e89-91d7-c5c46a2ead88';
  var SESSION = '26d814';

  function log(hypothesisId, location, message, data) {
    fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-Debug-Session-Id': SESSION },
      body: JSON.stringify({
        sessionId: SESSION,
        runId: data && data.runId ? data.runId : 'pre-fix',
        hypothesisId: hypothesisId,
        location: location,
        message: message,
        data: data || {},
        timestamp: Date.now()
      })
    }).catch(function () {});
  }

  var SHEET_SELECTORS = [
    '.popup-sheet', '.confirm-sheet', '.success-sheet', '.fb-sheet',
    '.modal-sheet', '.opt-sheet', '.reschedule-sheet'
  ].join(',');

  function measurePopup(overlay, sheet) {
    var vh = window.innerHeight;
    var vw = window.innerWidth;
    var sheetRect = sheet.getBoundingClientRect();
    var cta = sheet.querySelector(
      '.fb-done-btn, .confirm-done-btn, .add-all-btn, .rsc-confirm-btn, ' +
      '.modal-confirm-btn, .sf-start, .sf-later, button[class*="confirm"], button[class*="done"]'
    );
    var footer = sheet.querySelector(
      '.popup-footer, .fb-footer, .success-footer, .modal-footer, .rsc-footer'
    );
    var scrollArea = sheet.querySelector(
      '.popup-body, .fb-content, .success-scroll, .opt-scroll, .modal-content, .rsc-content'
    );
    var ctaRect = cta ? cta.getBoundingClientRect() : null;
    var styles = window.getComputedStyle(sheet);

    log('H1', 'popup-debug.js:measure', 'sheet scroll container check', {
      page: location.pathname.split('/').pop() || 'index',
      overlayClass: overlay.className,
      sheetClass: sheet.className,
      sheetOverflowY: styles.overflowY,
      sheetDisplay: styles.display,
      sheetFlexDirection: styles.flexDirection,
      hasDedicatedScrollArea: !!scrollArea,
      scrollAreaOverflow: scrollArea ? window.getComputedStyle(scrollArea).overflowY : null,
      ctaInsideSheet: !!cta,
      hasStickyFooter: !!footer
    });

    log('H2', 'popup-debug.js:measure', 'viewport height units', {
      page: location.pathname.split('/').pop() || 'index',
      overlayClass: overlay.className,
      innerHeight: vh,
      innerWidth: vw,
      sheetHeight: Math.round(sheetRect.height),
      sheetMaxHeight: styles.maxHeight,
      sheetHeightStyle: styles.height,
      sheetExceedsViewport: sheetRect.height > vh,
      sheetBottom: Math.round(sheetRect.bottom),
      viewportBottom: vh
    });

    log('H3', 'popup-debug.js:measure', 'flex child shrink check', {
      page: location.pathname.split('/').pop() || 'index',
      overlayClass: overlay.className,
      scrollAreaMinHeight: scrollArea ? window.getComputedStyle(scrollArea).minHeight : 'n/a',
      scrollAreaFlex: scrollArea ? window.getComputedStyle(scrollArea).flex : 'n/a',
      sheetMinHeight: styles.minHeight
    });

    log('H4', 'popup-debug.js:measure', 'cta visibility check', {
      page: location.pathname.split('/').pop() || 'index',
      overlayClass: overlay.className,
      ctaText: cta ? (cta.textContent || '').trim().slice(0, 40) : null,
      ctaTop: ctaRect ? Math.round(ctaRect.top) : null,
      ctaBottom: ctaRect ? Math.round(ctaRect.bottom) : null,
      ctaBelowFold: ctaRect ? ctaRect.bottom > vh : null,
      ctaPartiallyHidden: ctaRect ? ctaRect.top >= vh : null,
      footerExists: !!footer,
      ctaInFooter: footer && cta ? footer.contains(cta) : false
    });

    log('H5', 'popup-debug.js:measure', 'sheet width check', {
      page: location.pathname.split('/').pop() || 'index',
      overlayClass: overlay.className,
      sheetWidth: Math.round(sheetRect.width),
      viewportWidth: vw,
      sheetWidthRatio: vw ? +(sheetRect.width / vw).toFixed(2) : null,
      overlayMaxWidth: window.getComputedStyle(overlay).maxWidth
    });
  }

  function inspectOpenPopups() {
    document.querySelectorAll(
      '.popup-overlay.open, .confirm-overlay.open, .success-overlay.open, .fb-overlay.open, ' +
      '.modal-overlay.open, .opt-overlay.open, .reschedule-overlay.open'
    ).forEach(function (overlay) {
      var sheet = overlay.querySelector(SHEET_SELECTORS);
      if (sheet) measurePopup(overlay, sheet);
    });
  }

  var observer = new MutationObserver(function (mutations) {
    mutations.forEach(function (m) {
      if (m.type === 'attributes' && m.attributeName === 'class' && m.target.classList.contains('open')) {
        setTimeout(inspectOpenPopups, 350);
      }
    });
  });

  document.querySelectorAll(
    '.popup-overlay, .confirm-overlay, .success-overlay, .fb-overlay, ' +
    '.modal-overlay, .opt-overlay, .reschedule-overlay'
  ).forEach(function (el) {
    observer.observe(el, { attributes: true, attributeFilter: ['class'] });
  });

  window.addEventListener('resize', function () {
    if (document.querySelector('.open')) setTimeout(inspectOpenPopups, 100);
  });

  log('INIT', 'popup-debug.js:init', 'popup debug instrumentation ready', {
    page: location.pathname.split('/').pop() || 'index',
    viewport: { w: window.innerWidth, h: window.innerHeight }
  });
})();
// #endregion
