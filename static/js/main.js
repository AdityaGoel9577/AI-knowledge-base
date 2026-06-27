(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    initSidebar();
    initFlashDismiss();
    initConfirm();
    initFileValidation();
    initPasswordToggle();
    initChatScroll();
    initRenameDialog();
    initCopyButtons();
  });

  // Mobile sidebar open/close toggle
  function initSidebar() {
    var sidebar = document.getElementById('sidebar');
    var overlay = document.getElementById('sidebar-overlay');
    var toggle = document.getElementById('sidebar-toggle');
    if (!sidebar || !toggle) return;

    toggle.addEventListener('click', function () {
      var isOpen = !sidebar.classList.contains('-translate-x-full');
      if (isOpen) {
        sidebar.classList.add('-translate-x-full');
        if (overlay) overlay.classList.add('hidden');
      } else {
        sidebar.classList.remove('-translate-x-full');
        if (overlay) overlay.classList.remove('hidden');
      }
    });

    if (overlay) {
      overlay.addEventListener('click', function () {
        sidebar.classList.add('-translate-x-full');
        overlay.classList.add('hidden');
      });
    }
  }

  // Flash message dismiss button
  function initFlashDismiss() {
    document.querySelectorAll('[data-flash-dismiss]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var alert = this.closest('[role="alert"]');
        if (alert) alert.remove();
      });
    });
  }

  // Confirm before destructive form submissions
  function initConfirm() {
    document.querySelectorAll('[data-confirm]').forEach(function (el) {
      el.addEventListener('click', function (e) {
        if (!confirm(this.dataset.confirm)) e.preventDefault();
      });
    });
  }

  // Client-side file extension check (server re-validates)
  function initFileValidation() {
    var input = document.getElementById('file-input');
    if (!input) return;
    input.addEventListener('change', function () {
      var allowed = ['pdf', 'docx', 'txt', 'md', 'markdown'];
      var file = this.files[0];
      var feedback = document.getElementById('file-feedback');
      if (!file) return;
      var ext = file.name.split('.').pop().toLowerCase();
      if (!allowed.includes(ext)) {
        if (feedback) {
          feedback.textContent = 'Only PDF, DOCX, TXT, and Markdown files are allowed.';
          feedback.classList.remove('hidden');
        }
        this.value = '';
      } else {
        if (feedback) feedback.classList.add('hidden');
      }
    });
  }

  // Password show/hide toggle on auth pages
  function initPasswordToggle() {
    document.querySelectorAll('[data-pw-toggle]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var input = document.getElementById(this.dataset.pwToggle);
        if (!input) return;
        var show = input.type === 'password';
        input.type = show ? 'text' : 'password';
        var icon = this.querySelector('.material-symbols-outlined');
        if (icon) icon.textContent = show ? 'visibility_off' : 'visibility';
      });
    });
  }

  // Auto-scroll chat window to latest message
  function initChatScroll() {
    var win = document.getElementById('chat-window');
    if (win) win.scrollTop = win.scrollHeight;
  }

  // Rename dialog (native <dialog> element — no Bootstrap needed)
  function initRenameDialog() {
    var dialog = document.getElementById('rename-dialog');
    var openBtn = document.getElementById('rename-open');
    var closeBtn = document.getElementById('rename-close');
    if (!dialog) return;
    if (openBtn) {
      openBtn.addEventListener('click', function () { dialog.showModal(); });
    }
    if (closeBtn) {
      closeBtn.addEventListener('click', function () { dialog.close(); });
    }
    // Click on backdrop closes dialog
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) dialog.close();
    });
  }

  // Copy AI answer to clipboard (client-side only)
  function initCopyButtons() {
    document.querySelectorAll('.copy-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var bubble = this.closest('.bubble-content');
        if (!bubble) return;
        var answerEl = bubble.querySelector('.ai-answer');
        if (answerEl && navigator.clipboard) {
          navigator.clipboard.writeText(answerEl.textContent || '');
        }
      });
    });
  }
})();
