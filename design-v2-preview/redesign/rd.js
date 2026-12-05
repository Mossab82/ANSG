/* AqabaIMS V2 redesign prototypes: interaction layer (no framework, works from a file or a static host).
   Shows the behaviour the direction proposes; the figures are the Beta's synthetic data. */
(function () {
  "use strict";
  var RD = window.RD || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var norm = function (s) {
    return (s || "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي").replace(/[ً-ْـ]/g, "").toLowerCase();
  };
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function toast(msg, undo) {
    var t = el("div", { class: "toast", role: "status" }, "<span>" + msg + "</span>");
    if (undo) {
      var b = el("button", { class: "btn sm ghost", type: "button" }, "تراجع");
      b.onclick = function () { undo(); t.remove(); };
      t.appendChild(b);
    }
    document.body.appendChild(t);
    setTimeout(function () { t.classList.add("out"); setTimeout(function () { t.remove(); }, 400); }, 5200);
  }

  /* ---------- 1. command palette: every function the role may use (DF-04: nothing hidden) ---------- */
  var funcs = RD.funcs || [];
  var records = RD.records || [];
  var pal = el("div", { class: "pal", role: "dialog", "aria-modal": "true", "aria-label": "البحث الشامل", hidden: "" },
    '<div class="pal-box"><div class="pal-in"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>' +
    '<input type="search" aria-label="ابحث عن وظيفة أو مدرسة أو موظف" placeholder="ابحث عن وظيفة، مدرسة، موظف، رقم وزاري…" autocomplete="off">' +
    '<kbd>Esc</kbd></div><div class="pal-tabs" role="tablist"><button type="button" data-m="all" aria-selected="true">الكل</button>' +
    '<button type="button" data-m="funcs">كل وظائفي (' + funcs.length + ')</button><button type="button" data-m="recs">السجلات</button></div>' +
    '<div class="pal-list" role="listbox"></div><div class="pal-ft">↑↓ للتنقل · Enter للفتح · تظهر هنا كل وظيفة تملك صلاحيتها، ' +
    'كما في القائمة الحالية تمامًا (' + funcs.length + ' وظيفة لهذا الدور)</div></div>');
  document.body.appendChild(pal);
  var input = $("input", pal), list = $(".pal-list", pal), mode = "all", active = 0, last = null;
  function render() {
    var q = norm(input.value.trim());
    var items = [];
    if (mode !== "recs") funcs.forEach(function (f) {
      if (!q || norm(f[1] + " " + f[0]).indexOf(q) >= 0) items.push({ g: f[0], t: f[1], s: "وظيفة", href: f[2] });
    });
    if (mode !== "funcs") records.forEach(function (r) {
      if (!q || norm(r.t + " " + (r.k || "")).indexOf(q) >= 0) items.push({ g: r.g, t: r.t, s: r.s, href: r.href || "#" });
    });
    if (mode === "all" && !q) items = items.slice(0, 9);
    var html = "", group = null;
    items.forEach(function (it, i) {
      if (it.g !== group) { group = it.g; html += '<div class="pal-g">' + group + "</div>"; }
      html += '<a role="option" class="pal-it' + (i === active ? " on" : "") + '" href="' + it.href + '" data-i="' + i +
        '"><span>' + it.t + '</span><small>' + it.s + "</small></a>";
    });
    list.innerHTML = html || '<p class="pal-empty">لا نتيجة. جرّب اسمًا آخر أو اسأل المساعد.</p>';
  }
  function open(m) {
    last = document.activeElement; mode = m || "all"; active = 0;
    $$(".pal-tabs button", pal).forEach(function (b) { b.setAttribute("aria-selected", b.dataset.m === mode); });
    pal.hidden = false; input.value = ""; render(); input.focus();
  }
  function close() { pal.hidden = true; if (last) last.focus(); }
  input.addEventListener("input", function () { active = 0; render(); });
  pal.addEventListener("click", function (e) {
    if (e.target === pal) close();
    var b = e.target.closest(".pal-tabs button");
    if (b) { mode = b.dataset.m; active = 0; $$(".pal-tabs button", pal).forEach(function (x) { x.setAttribute("aria-selected", x === b); }); render(); input.focus(); }
    var a = e.target.closest(".pal-it");
    if (a && a.getAttribute("href").charAt(0) === "/") { e.preventDefault(); toast("في النظام تفتح: " + a.textContent.trim() + " — " + a.getAttribute("href")); close(); }
  });
  input.addEventListener("keydown", function (e) {
    var its = $$(".pal-it", list);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault(); active = (active + (e.key === "ArrowDown" ? 1 : its.length - 1)) % Math.max(its.length, 1);
      its.forEach(function (x, i) { x.classList.toggle("on", i === active); }); if (its[active]) its[active].scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter" && its[active]) { its[active].click(); if (its[active].getAttribute("href").charAt(0) !== "/") location.href = its[active].href; }
  });
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); open(); }
    else if (e.key === "Escape") { if (!pal.hidden) close(); closeDrawer(); closeDialog(); }
  });
  $$(".search").forEach(function (s) {
    s.setAttribute("tabindex", "0"); s.setAttribute("role", "button"); s.setAttribute("aria-label", "البحث الشامل (Ctrl K)");
    s.addEventListener("click", function () { open(); });
    s.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
  });
  $$("[data-all-funcs]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); open("funcs"); }); });

  /* ---------- 2. segmented switches and view toggles ---------- */
  $$(".seg").forEach(function (seg) {
    $$("span", seg).forEach(function (s) {
      s.setAttribute("role", "button"); s.setAttribute("tabindex", "0");
      var go = function () {
        $$("span", seg).forEach(function (x) { x.classList.toggle("on", x === s); x.setAttribute("aria-pressed", x === s); });
        if (s.dataset.view) $$("[data-viewof='" + seg.dataset.views + "']").forEach(function (v) { v.hidden = v.dataset.view !== s.dataset.view; });
        if (s.dataset.queue) $$(".todo li", s.closest(".card")).forEach(function (li) { li.hidden = s.dataset.queue !== "all" && li.dataset.q !== s.dataset.queue; });
      };
      s.addEventListener("click", go);
      s.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
    });
  });
  $$("[data-cols]").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = document.getElementById(b.dataset.cols), on = t.classList.toggle("allcols");
      b.setAttribute("aria-pressed", on); b.textContent = on ? "الأعمدة الأساسية" : "عرض كل الأعمدة (" + b.dataset.n + ")";
    });
  });

  /* ---------- 3. filters that really filter ---------- */
  $$(".filter[data-f]").forEach(function (f) {
    f.setAttribute("role", "button"); f.setAttribute("tabindex", "0"); f.setAttribute("aria-pressed", f.classList.contains("on"));
    var go = function () {
      f.classList.toggle("on"); f.setAttribute("aria-pressed", f.classList.contains("on"));
      var card = f.closest(".card"), on = $$(".filter.on[data-f]", card).map(function (x) { return x.dataset.f; });
      var shown = 0;
      $$("tbody tr[data-tags]", card).forEach(function (tr) {
        var ok = on.every(function (k) { return (" " + tr.dataset.tags + " ").indexOf(" " + k + " ") >= 0; }) &&
          (!tr.dataset.needs || on.indexOf(tr.dataset.needs) >= 0);
        tr.hidden = !ok; if (ok) shown++;
      });
      var c = $("[data-count]", card); if (c) c.textContent = shown;
    };
    f.addEventListener("click", go);
    f.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });

  /* ---------- 4. work queue: act in place, with undo ---------- */
  $$(".todo li").forEach(function (li) {
    var b = $(".btn", li); if (!b || b.textContent.trim() === "—") { if (b) b.setAttribute("aria-disabled", "true"); return; }
    b.setAttribute("role", "button");
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var panel = li.nextElementSibling && li.nextElementSibling.classList.contains("todo-panel") ? li.nextElementSibling : null;
      if (panel) { panel.remove(); b.setAttribute("aria-expanded", "false"); return; }
      panel = el("li", { class: "todo-panel" }, (li.dataset.detail || "تفاصيل الإجراء تظهر هنا دون مغادرة الصفحة.") +
        '<div class="todo-acts"><button type="button" class="btn sm primary" data-done>' + (li.dataset.verb || "تم") +
        '</button><a class="btn sm ghost" href="#">فتح الشاشة الكاملة</a></div>');
      li.after(panel); b.setAttribute("aria-expanded", "true"); $("[data-done]", panel).focus();
      $("[data-done]", panel).onclick = function () {
        panel.remove(); li.classList.add("done");
        var n = document.querySelector(".nav a[aria-current] .count, .nav .count.hot"); var before = n ? n.textContent : null;
        if (n && +n.textContent > 0) n.textContent = +n.textContent - 1;
        toast("سُجّل الإجراء في سجل التدقيق: " + $("b", li).textContent.slice(0, 48) + "…", function () {
          li.classList.remove("done"); if (n) n.textContent = before;
        });
      };
    });
  });

  /* ---------- 5. assistant in the page's context ---------- */
  $$(".ai").forEach(function (box) {
    var answers = RD.answers || [];
    $$(".q", box).forEach(function (q, i) {
      q.setAttribute("role", "button");
      q.addEventListener("click", function (e) {
        e.preventDefault();
        var old = $(".ans", box); if (old) old.remove();
        var a = answers[i] || { t: "يجيب المساعد من بيانات هذه الصفحة ضمن صلاحياتك، مع رابط لكل مصدر.", s: [] };
        var src = (a.s || []).map(function (x) { return '<a href="#">' + x + "</a>"; }).join(" · ");
        var ans = el("div", { class: "ans", "aria-live": "polite" }, '<div class="ans-q">' + q.textContent + "</div><p>" + a.t + "</p>" +
          (src ? '<div class="src">المصادر: ' + src + "</div>" : "") + '<div class="src">إجابة توضيحية في النموذج؛ في النظام تُبنى من البيانات الفعلية وتحترم الصلاحيات.</div>');
        q.parentNode.insertBefore(ans, $(".box", box));
      });
    });
  });

  /* ---------- 6. tabs with panels ---------- */
  $$(".tabs").forEach(function (tabs) {
    var links = $$("a", tabs);
    tabs.setAttribute("role", "tablist");
    links.forEach(function (a) {
      a.setAttribute("role", "tab"); a.setAttribute("aria-selected", a.hasAttribute("aria-current"));
      a.addEventListener("click", function (e) {
        e.preventDefault();
        links.forEach(function (x) { x.removeAttribute("aria-current"); x.setAttribute("aria-selected", "false"); });
        a.setAttribute("aria-current", "page"); a.setAttribute("aria-selected", "true");
        var key = a.dataset.tab;
        $$("[data-panel]").forEach(function (p) { p.hidden = p.dataset.panel !== key; });
      });
    });
  });

  /* ---------- 7. side drawer (records) ---------- */
  var drawer = el("aside", { class: "drawer", hidden: "", role: "dialog", "aria-modal": "true", "aria-label": "السجلات" });
  document.body.appendChild(drawer);
  function closeDrawer() { if (!drawer.hidden) { drawer.hidden = true; document.body.classList.remove("dim"); } }
  $$("[data-drawer]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var tpl = document.getElementById(b.dataset.drawer);
      drawer.innerHTML = '<div class="drawer-hd"><b>' + tpl.dataset.title + '</b><button type="button" class="iconbtn" aria-label="إغلاق">✕</button></div>' + tpl.innerHTML;
      drawer.hidden = false; document.body.classList.add("dim");
      $(".drawer-hd button", drawer).onclick = closeDrawer; $(".drawer-hd button", drawer).focus();
    });
  });

  /* ---------- 8. dangerous actions: confirm by typing the name (DF-06) ---------- */
  var dlg = el("div", { class: "pal", hidden: "", role: "alertdialog", "aria-modal": "true", "aria-labelledby": "dlg-h" });
  document.body.appendChild(dlg);
  function closeDialog() { dlg.hidden = true; }
  $$("[data-confirm-name]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var name = b.dataset.confirmName;
      dlg.innerHTML = '<div class="pal-box dlg"><h2 id="dlg-h">حذف ' + name + "؟</h2><p class=\"small\">" + (b.dataset.consequence || "") +
        '</p><label class="small" for="dlg-in">اكتب اسم المدرسة للتأكيد</label><input id="dlg-in" class="inp" autocomplete="off">' +
        '<div class="todo-acts"><button type="button" class="btn danger" disabled data-go>حذف نهائي</button><button type="button" class="btn ghost" data-x>إلغاء</button></div>' +
        '<p class="xs muted">يبقى الحذف لمن يملك صلاحيته فقط، ويُسجَّل في سجل التدقيق بالسبب والمستخدم والوقت.</p></div>';
      dlg.hidden = false;
      var inp = $("#dlg-in", dlg), go = $("[data-go]", dlg);
      inp.focus();
      inp.oninput = function () { go.disabled = inp.value.trim() !== name; };
      $("[data-x]", dlg).onclick = closeDialog;
      go.onclick = function () { closeDialog(); toast("النموذج لا يحذف شيئًا. في النظام: يُحذف ويُسجَّل في سجل التدقيق."); };
    });
  });

  /* ---------- 9. honest link behaviour in a static prototype ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href='#']");
    if (a && !a.closest(".tabs") && !a.hasAttribute("data-drawer") && !a.hasAttribute("data-all-funcs") && !a.closest(".todo") && !a.closest(".ai") && !a.hasAttribute("data-confirm-name")) {
      e.preventDefault(); toast("في النظام يفتح هذا: " + (a.textContent.trim() || a.getAttribute("aria-label") || "الصفحة"));
    }
  });
})();
