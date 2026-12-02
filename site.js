/* Copyright (c) 2026 Martial Systems LLC. All rights reserved.
   Local behavior only. Does not send, store, or log what a visitor types. */
(function () {
  var el = document.getElementById("open-status");
  if (el) {
    var map = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    var spec = {};
    (el.getAttribute("data-hours") || "").split(",").forEach(function (part) {
      var bits = part.split(":");
      spec[bits[0]] = bits[1] || "closed";
    });
    var fmt = new Intl.DateTimeFormat("en-US", {
      timeZone: el.getAttribute("data-tz") || "America/Indiana/Indianapolis",
      weekday: "short",
      hour: "2-digit",
      minute: "2-digit",
      hourCycle: "h23"
    });
    var day = 0;
    var mins = 0;
    fmt.formatToParts(new Date()).forEach(function (p) {
      if (p.type === "weekday") day = map[p.value] || 0;
      if (p.type === "hour") mins += parseInt(p.value, 10) * 60;
      if (p.type === "minute") mins += parseInt(p.value, 10);
    });
    var row = document.querySelector('.hours tr[data-day="' + day + '"]');
    if (row) row.classList.add("is-today");
    var span = spec[String(day)] || "closed";
    var open = false;
    if (span !== "closed") {
      var ab = span.split("-");
      var a = parseInt(ab[0], 10);
      var b = parseInt(ab[1], 10);
      var start = Math.floor(a / 100) * 60 + (a % 100);
      var end = Math.floor(b / 100) * 60 + (b % 100);
      open = mins >= start && mins < end;
    }
    el.classList.add(open ? "open" : "closed");
    el.querySelector("b").textContent = open ? "Open now" : "Closed now";
  }

  document.querySelectorAll("[data-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var kind = btn.getAttribute("data-filter");
      document.querySelectorAll("[data-filter]").forEach(function (b) {
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      document.querySelectorAll("[data-kind]").forEach(function (card) {
        card.hidden = kind !== "all" && card.getAttribute("data-kind") !== kind;
      });
    });
  });

  function clearFields(root) {
    root.querySelectorAll("input, textarea, select").forEach(function (field) {
      if (field.type === "checkbox" || field.type === "radio") field.checked = false;
      else field.value = "";
    });
  }

  var history = document.getElementById("history-ui");
  if (history) {
    var finish = document.getElementById("history-finish");
    finish.addEventListener("click", function () {
      var ack = document.getElementById("ack");
      var err = document.getElementById("history-err");
      if (!ack.checked) {
        err.textContent = "Check the notice acknowledgment. It is not pre-checked, and this demo does not store it.";
        ack.focus();
        return;
      }
      err.textContent = "";
      clearFields(history);
      var done = document.getElementById("history-done");
      done.hidden = false;
      done.focus();
    });
  }

  var appt = document.getElementById("appt-ui");
  if (appt) {
    document.getElementById("appt-finish").addEventListener("click", function () {
      var err = document.getElementById("appt-err");
      var phone = document.getElementById("appt-phone");
      var picked = appt.querySelector('input[name="visit"]:checked');
      var digits = (phone.value || "").replace(/\D/g, "");
      if (!picked || digits.length < 10) {
        err.textContent = "Choose a visit type and enter a 10-digit phone number. Nothing is sent either way.";
        (picked ? phone : appt.querySelector('input[name="visit"]')).focus();
        return;
      }
      err.textContent = "";
      clearFields(appt);
      var done = document.getElementById("appt-done");
      done.hidden = false;
      done.focus();
    });
  }

  function jumpHash() {
    var hash = location.hash;
    if (!hash || hash === "#") return;
    var id = decodeURIComponent(hash.slice(1));
    var el = document.getElementById(id);
    if (!el) return;
    var header = document.querySelector("header.site");
    var ht = header ? header.getBoundingClientRect().bottom : 0;
    var y = window.scrollY + el.getBoundingClientRect().top - ht - 12;
    var html = document.documentElement;
    var prev = html.style.scrollBehavior;
    html.style.scrollBehavior = "auto";
    window.scrollTo(0, Math.max(0, Math.round(y)));
    html.style.scrollBehavior = prev;
  }
  var jumpTries = 0;
  function keepJump() {
    jumpHash();
    jumpTries += 1;
    if (jumpTries < 40) setTimeout(keepJump, 50);
  }
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  keepJump();
  window.addEventListener("load", function () { jumpTries = 0; keepJump(); });
  window.addEventListener("pageshow", jumpHash);
  window.addEventListener("hashchange", function () { jumpTries = 0; keepJump(); });
  function stopJump() { jumpTries = 99; }
  window.addEventListener("wheel", stopJump, { passive: true });
  window.addEventListener("touchstart", stopJump, { passive: true });
  window.addEventListener("keydown", function (e) {
    var keys = ["ArrowDown", "ArrowUp", "PageDown", "PageUp", " ", "Home", "End"];
    if (keys.indexOf(e.key) !== -1) stopJump();
  });
})();
