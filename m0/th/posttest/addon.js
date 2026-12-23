/* TDWI add-on: content language (EN/TH) and visual tab order.
   Loaded after the page's own scripts. Needs window.__tr (exposed by the read-aloud script).
   Storyline Text variable read by this page:
     ContentLang = "English" | "Thai"   (on-screen text; captions and audio follow the same language)
   Testing outside Storyline: add ?lang=th to the page address. */
(function () {
  "use strict";
  const T = window.__tr; if (!T) return;
  const stage = document.getElementById("stage");
  const BR = /\[([^\]\n]{1,60})\]/g;                       // [placeholder] markers are for country teams; show the word only
  const strip = s => s.replace(BR, "$1");
  const HAS_TH = /[\u0E00-\u0E7F]/, HAS_AZ = /[A-Za-z]/;
  const norm = v => /^(th|thai|ไทย|ภาษาไทย)$/i.test(String(v || "").trim()) ? "th" : "en";
  let lang = norm(new URLSearchParams(location.search).get("lang"));
  const MISS = window.__trMiss = new Set();
  { const st = document.createElement("style"); st.textContent = 'html[lang="th"] .tag { width: auto; min-width: 140px; padding: 0 18px; white-space: nowrap; }'; document.head.appendChild(st); }   // Thai labels run longer

  function player() { let w = window; for (let i = 0; i < 6; i++) { try { if (typeof w.GetPlayer === "function") return w.GetPlayer(); } catch (e) {} if (w === w.parent) break; w = w.parent; } return null; }

  /* translate one string (keeps its leading/trailing spaces) */
  function tr(src) {
    const m = src.match(/^(\s*)([\s\S]*?)(\s*)$/), core = strip(m[2]);
    if (!core || lang === "en" || !HAS_AZ.test(core) || HAS_TH.test(core)) return m[1] + core + m[3];
    const t = T.th(m[2].trim()) || T.th(core);
    if (t) return m[1] + t + m[3];
    MISS.add(core); return m[1] + core + m[3];
  }

  /* originals are kept so the page can switch back and forth */
  const ORIG = new WeakMap(), ATTR = ["aria-label", "placeholder", "title"], AORIG = new WeakMap();
  let busy = false;
  function doText(n) {
    let o = ORIG.get(n);
    if (o === undefined || (n.data !== o.out)) { o = { src: n.data, out: null }; ORIG.set(n, o); }   // page changed the text: that is the new source
    const out = tr(o.src); o.out = out; if (n.data !== out) n.data = out;
  }
  function doAttrs(e) {
    let map = AORIG.get(e); if (!map) { map = {}; AORIG.set(e, map); }
    ATTR.forEach(a => { if (!e.hasAttribute(a)) return; const cur = e.getAttribute(a), rec = map[a];
      if (!rec || cur !== rec.out) map[a] = { src: cur, out: null };
      const out = tr(map[a].src); map[a].out = out; if (cur !== out) e.setAttribute(a, out); });
  }
  function apply(root) {
    if (!root) return; busy = true;
    try {
      if (root.nodeType === 3) { if (!root.parentElement || !root.parentElement.closest("script,style")) doText(root); return; }
      if (root.nodeType !== 1) return;
      if (root.matches("script,style")) return;
      doAttrs(root);
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); let x;
      while ((x = w.nextNode())) {
        if (x.nodeType === 1) { if (x.matches("script,style")) continue; doAttrs(x); }
        else if (x.data.trim() && !x.parentElement.closest("script,style")) doText(x);
      }
    } finally { busy = false; }
  }
  const ROOTS = () => [stage, document.getElementById("live")].filter(Boolean);
  function applyAll() { document.documentElement.lang = lang; ROOTS().forEach(apply); }
  const mo = new MutationObserver(list => { if (busy) return; const seen = new Set();
    list.forEach(m => { if (m.type === "characterData") seen.add(m.target);
      else if (m.type === "attributes") seen.add(m.target);
      else m.addedNodes.forEach(n => seen.add(n)); });
    seen.forEach(apply); });
  ROOTS().forEach(r => mo.observe(r, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ATTR }));

  function readLang() { const p = player(); if (!p || typeof p.GetVar !== "function") return;
    let v; try { v = p.GetVar("ContentLang"); } catch (e) { return; }
    if (v === undefined || v === null || v === "") return; const nl = norm(v); if (nl !== lang) { lang = nl; applyAll(); T.setLang(lang); } }
  readLang(); applyAll(); T.setLang(lang); setInterval(readLang, 400);
  window.__setContentLang = l => { lang = norm(l); applyAll(); T.setLang(lang); };

  /* ---------- tab order: top-left to bottom-right, inside the open dialog or the current screen ---------- */
  const FOC = "button:not([disabled]), a[href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]";
  const shown = n => { if (n.closest("[aria-hidden='true'], .hidden, [hidden]")) return false; const r = n.getClientRects(); if (!r.length) return false;
    const cs = getComputedStyle(n); return cs.visibility !== "hidden" && cs.display !== "none"; };
  function scope() {
    const dlg = [...document.querySelectorAll("[role=dialog], .award.on, .welcome, .dim:not(.hidden)")].filter(d => shown(d) && d.querySelector(FOC));
    if (dlg.length) return dlg[dlg.length - 1];
    return document.querySelector("#stage section.on") || stage;
  }
  function order(root) {
    const all = [...root.querySelectorAll(FOC)].filter(n => n.tabIndex >= 0 && shown(n));
    if (root.matches && root.matches("section")) all.push(...[...stage.querySelectorAll(":scope > " + FOC.split(", ").join(", :scope > "))].filter(n => n.tabIndex >= 0 && shown(n) && !root.contains(n)));
    // grouped controls (radio groups, card groups) move as one block, in their own order
    const units = []; const byGroup = new Map();
    all.forEach(n => { const g = n.parentElement && n.parentElement.closest("[role=radiogroup], [role=group]"); const key = g && root.contains(g) && g !== root ? g : n;
      if (!byGroup.has(key)) { byGroup.set(key, []); units.push(key); } byGroup.get(key).push(n); });
    const pos = k => { const r = (byGroup.get(k)[0]).getBoundingClientRect(); return { t: r.top, l: r.left, h: r.height }; };
    const P = new Map(units.map(u => [u, pos(u)]));
    units.sort((a, b) => { const A = P.get(a), B = P.get(b), band = Math.min(A.h, B.h) * .5 + 4; return Math.abs(A.t - B.t) < band ? A.l - B.l : A.t - B.t; });
    return units.flatMap(u => byGroup.get(u));
  }
  const endS = document.createElement("span"); endS.tabIndex = 0; endS.className = "sr"; endS.id = "tabEnd"; document.body.appendChild(endS);
  const setEnd = () => { endS.textContent = lang === "th" ? "จบหน้าจอนี้" : "End of screen"; }; setEnd(); setInterval(setEnd, 1000);
  addEventListener("keydown", e => {
    if (e.key !== "Tab" || e.altKey || e.ctrlKey || e.metaKey) return;
    const a = document.activeElement, list = order(scope());
    if (a === endS) { if (e.shiftKey && list.length) { e.preventDefault(); list[list.length - 1].focus(); } return; }   // Tab from here leaves the page (to the player)
    if (!list.length) return;
    let i = list.indexOf(a);
    if (i < 0) { const inRoving = a && a.closest && a.closest("[role=radiogroup]"); if (inRoving) i = list.findIndex(n => inRoving.contains(n)); }
    const j = i < 0 ? (e.shiftKey ? list.length - 1 : 0) : i + (e.shiftKey ? -1 : 1);
    if (j >= list.length) { e.preventDefault(); endS.focus(); return; }   // one more Tab leaves the page
    if (j < 0) return;                                                     // Shift+Tab from the first item leaves the page backwards
    e.preventDefault(); list[j].focus();
  }, true);
})();
