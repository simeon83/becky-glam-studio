/* =====================================================================
   BECKY GLAM STUDIO — "Amara" AI Concierge widget
   Talks to /.netlify/functions/chat (server-side Claude API call).
   No API key ever touches this file or the browser.
   ===================================================================== */
(function () {
  "use strict";

  var ENDPOINT = "/.netlify/functions/chat";
  var STORAGE_KEY = "bgs_ai_chat_history";
  var TOOLTIP_SEEN_KEY = "bgs_ai_tooltip_seen";
  var MAX_STORED_MESSAGES = 24;

  var QUICK_REPLIES = [
    "What are your prices?",
    "I'd like to book an appointment",
    "What are your opening hours?",
    "What services do you offer?",
  ];

  document.addEventListener("DOMContentLoaded", init);

  function init() {
    var launcher = document.getElementById("ai-launcher");
    var panel = document.getElementById("ai-panel");
    var closeBtn = document.getElementById("ai-close");
    var tooltip = document.getElementById("ai-tooltip");
    var form = document.getElementById("ai-input-row");
    var input = document.getElementById("ai-input");
    var sendBtn = document.getElementById("ai-send");
    var messagesEl = document.getElementById("ai-messages");
    var quickRepliesEl = document.getElementById("ai-quick-replies");

    if (!launcher || !panel) return;

    var history = loadHistory();
    renderHistory();

    if (!history.length) {
      renderQuickReplies();
    } else {
      quickRepliesEl.remove();
    }

    if (!sessionStorage.getItem(TOOLTIP_SEEN_KEY) && tooltip) {
      setTimeout(function () { tooltip.classList.add("show"); }, 1800);
      setTimeout(function () { tooltip.classList.remove("show"); }, 8000);
    }

    launcher.addEventListener("click", function () {
      panel.classList.add("open");
      if (tooltip) tooltip.classList.remove("show");
      sessionStorage.setItem(TOOLTIP_SEEN_KEY, "1");
      input && input.focus();
      scrollToBottom();
    });
    if (closeBtn) closeBtn.addEventListener("click", function () { panel.classList.remove("open"); });

    if (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var text = (input.value || "").trim();
        if (!text) return;
        input.value = "";
        sendMessage(text);
      });
    }

    function loadHistory() {
      try {
        var raw = localStorage.getItem(STORAGE_KEY);
        return raw ? JSON.parse(raw) : [];
      } catch (e) { return []; }
    }

    function saveHistory() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(history.slice(-MAX_STORED_MESSAGES)));
      } catch (e) { /* ignore quota errors */ }
    }

    function renderHistory() {
      if (!messagesEl) return;
      history.forEach(function (m) { appendBubble(m.role, m.content, false); });
      scrollToBottom();
    }

    function renderQuickReplies() {
      if (!quickRepliesEl) return;
      QUICK_REPLIES.forEach(function (label) {
        var chip = document.createElement("button");
        chip.type = "button";
        chip.className = "ai-chip";
        chip.textContent = label;
        chip.addEventListener("click", function () { sendMessage(label); });
        quickRepliesEl.appendChild(chip);
      });
    }

    function appendBubble(role, text, animate) {
      var bubble = document.createElement("div");
      bubble.className = "ai-bubble " + (role === "user" ? "user" : "assistant");
      bubble.textContent = text;
      messagesEl.appendChild(bubble);
      if (animate) scrollToBottom();
      return bubble;
    }

    function scrollToBottom() {
      requestAnimationFrame(function () {
        if (messagesEl) messagesEl.scrollTop = messagesEl.scrollHeight;
      });
    }

    function setTyping(show) {
      var existing = document.getElementById("ai-typing-indicator");
      if (show && !existing) {
        var el = document.createElement("div");
        el.id = "ai-typing-indicator";
        el.className = "ai-typing";
        el.innerHTML = "<span></span><span></span><span></span>";
        messagesEl.appendChild(el);
        scrollToBottom();
      } else if (!show && existing) {
        existing.remove();
      }
    }

    function sendMessage(text) {
      if (quickRepliesEl && quickRepliesEl.parentNode) quickRepliesEl.remove();

      history.push({ role: "user", content: text });
      appendBubble("user", text, true);
      saveHistory();

      sendBtn && (sendBtn.disabled = true);
      setTyping(true);

      fetch(ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: history }),
      })
        .then(function (res) { return res.json().then(function (data) { return { ok: res.ok, data: data }; }); })
        .then(function (result) {
          setTyping(false);
          sendBtn && (sendBtn.disabled = false);
          if (result.ok && result.data.reply) {
            history.push({ role: "assistant", content: result.data.reply });
            appendBubble("assistant", result.data.reply, true);
            saveHistory();
          } else {
            var msg = (result.data && result.data.error) ||
              "I'm having trouble connecting right now — please try WhatsApp or call the studio directly.";
            var b = appendBubble("assistant", msg, true);
            b.classList.add("error");
          }
        })
        .catch(function () {
          setTyping(false);
          sendBtn && (sendBtn.disabled = false);
          var b = appendBubble(
            "assistant",
            "I'm having trouble connecting right now — please try WhatsApp or call the studio directly.",
            true
          );
          b.classList.add("error");
        });
    }
  }
})();
