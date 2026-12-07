(function () {
  'use strict';

  function setupTabGroup(tabAttr, panelAttr) {
    var tabs = Array.prototype.slice.call(document.querySelectorAll('[' + tabAttr + ']'));
    var panels = Array.prototype.slice.call(document.querySelectorAll('[' + panelAttr + ']'));
    if (!tabs.length || !panels.length) {
      return;
    }

    function activateTab(activeTab, moveFocus) {
      var targetKey = activeTab.getAttribute(tabAttr);

      tabs.forEach(function (tab) {
        var isSelected = tab === activeTab;
        tab.classList.toggle('is-active', isSelected);
        tab.setAttribute('aria-selected', isSelected ? 'true' : 'false');
        tab.setAttribute('tabindex', isSelected ? '0' : '-1');
      });

      panels.forEach(function (panel) {
        panel.hidden = panel.getAttribute(panelAttr) !== targetKey;
      });

      if (moveFocus) {
        activeTab.focus();
      }
    }

    var initialTab =
      tabs.find(function (tab) {
        return tab.getAttribute('aria-selected') === 'true';
      }) || tabs[0];
    activateTab(initialTab, false);

    tabs.forEach(function (tab, index) {
      tab.addEventListener('click', function () {
        activateTab(tab, false);
      });

      tab.addEventListener('keydown', function (event) {
        var nextIndex = null;
        if (event.key === 'ArrowRight') {
          nextIndex = (index + 1) % tabs.length;
        } else if (event.key === 'ArrowLeft') {
          nextIndex = (index - 1 + tabs.length) % tabs.length;
        } else if (event.key === 'Home') {
          nextIndex = 0;
        } else if (event.key === 'End') {
          nextIndex = tabs.length - 1;
        }

        if (nextIndex !== null) {
          event.preventDefault();
          activateTab(tabs[nextIndex], true);
        }
      });
    });
  }

  function initTabs() {
    setupTabGroup('data-qa-tab', 'data-qa-panel');
    setupTabGroup('data-qs-tab', 'data-qs-panel');
  }

  function createLiveRegion() {
    var region = document.createElement('div');
    region.setAttribute('aria-live', 'polite');
    region.setAttribute('aria-atomic', 'true');
    region.style.position = 'absolute';
    region.style.width = '1px';
    region.style.height = '1px';
    region.style.overflow = 'hidden';
    region.style.clip = 'rect(0, 0, 0, 0)';
    region.style.whiteSpace = 'nowrap';
    region.style.border = '0';
    document.body.appendChild(region);
    return region;
  }

  function fallbackCopyText(text) {
    var textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.setAttribute('readonly', '');
    textarea.style.position = 'fixed';
    textarea.style.left = '-9999px';
    textarea.style.top = '0';
    document.body.appendChild(textarea);
    textarea.select();
    textarea.setSelectionRange(0, textarea.value.length);
    var copied = false;
    try {
      copied = document.execCommand('copy');
    } catch (_err) {
      copied = false;
    }
    document.body.removeChild(textarea);
    return copied;
  }

  function writeClipboard(text) {
    if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
      return navigator.clipboard.writeText(text).then(
        function () {
          return true;
        },
        function () {
          return fallbackCopyText(text);
        }
      );
    }
    return Promise.resolve(fallbackCopyText(text));
  }

  function getCopyText(button) {
    if (button.hasAttribute('data-copy-text')) {
      return button.getAttribute('data-copy-text') || '';
    }
    var targetId = button.getAttribute('data-copy-target');
    if (!targetId) {
      return '';
    }
    var targetEl = document.getElementById(targetId);
    return targetEl ? (targetEl.textContent || '').trim() : '';
  }

  function initCopyButtons() {
    var buttons = Array.prototype.slice.call(
      document.querySelectorAll('[data-copy-target], [data-copy-text]')
    );
    if (!buttons.length) {
      return;
    }

    var liveRegion = createLiveRegion();

    buttons.forEach(function (button) {
      var originalLabel = button.textContent || 'Copy';
      var resetTimer = null;

      button.addEventListener('click', function () {
        var text = getCopyText(button);
        if (!text) {
          return;
        }

        writeClipboard(text).then(function (ok) {
          if (!ok) {
            liveRegion.textContent = 'Copy failed. Select and copy manually.';
            return;
          }

          if (resetTimer !== null) {
            window.clearTimeout(resetTimer);
          }

          button.textContent = 'Copied!';
          liveRegion.textContent = '';
          window.setTimeout(function () {
            liveRegion.textContent = 'Copied to clipboard.';
          }, 10);

          resetTimer = window.setTimeout(function () {
            button.textContent = originalLabel;
            resetTimer = null;
          }, 2000);
        });
      });
    });
  }

  function initMobileNav() {
    var toggle = document.querySelector('.nav-toggle');
    var menu = document.getElementById('nav-menu');
    if (!toggle || !menu) {
      return;
    }

    function setOpen(isOpen) {
      menu.classList.toggle('is-open', isOpen);
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    }

    toggle.addEventListener('click', function () {
      var currentlyOpen = menu.classList.contains('is-open');
      setOpen(!currentlyOpen);
    });

    menu.addEventListener('click', function (event) {
      if (event.target && event.target.closest('a')) {
        setOpen(false);
      }
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menu.classList.contains('is-open')) {
        setOpen(false);
        toggle.focus();
      }
    });

    document.addEventListener('click', function (event) {
      if (!menu.classList.contains('is-open')) {
        return;
      }
      if (!menu.contains(event.target) && !toggle.contains(event.target)) {
        setOpen(false);
      }
    });
  }

  function init() {
    initTabs();
    initCopyButtons();
    initMobileNav();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
