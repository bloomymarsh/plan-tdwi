/* TDWI add-on: content language (EN/TH) and visual tab order.
   Loaded after the page's own scripts. Needs window.__tr (exposed by the read-aloud script).
   Storyline Text variable read by this page:
     ContentLang = "English" | "Thai"   (on-screen text; captions and audio follow the same language)
   Testing outside Storyline: add ?lang=th to the page address.
   Keyboard: arrow keys or W/A/S/D move focus up/left/down/right to the nearest item. */
(function () {
  "use strict";
  const T = window.__tr; if (!T) return;
  const stage = document.getElementById("stage");
  const BR = /\[([^\]\n]{1,60})\]/g;                       // [placeholder] markers are for country teams; show the word only
  const strip = s => s.replace(BR, "$1");
  const HAS_TH = /[\u0E00-\u0E7F]/, HAS_AZ = /[A-Za-z]/;
  const L2 = window.TDWI_L2 || "th";   // second language of this country build; inside the engine it always uses the "th" slot
  const norm = v => /^(th|thai|ไทย|ภาษาไทย|id|indonesian|bahasa indonesia|ms|malay|bahasa melayu|fil|filipino|tagalog|vi|vietnamese|tiếng việt|my|burmese|myanmar|lo|lao|tet|tetum|zh|chinese|中文|km|khmer|ខ្មែរ|ភាសាខ្មែរ)$/i.test(String(v || "").trim()) ? "th" : "en";
  let lang = norm(new URLSearchParams(location.search).get("lang"));
  const MISS = window.__trMiss = new Set();
  { const st = document.createElement("style"); st.textContent = 'html:not([lang="en"]) .tag { width: auto; min-width: 140px; padding: 0 18px; white-space: nowrap; }'   // Thai labels run longer
      + ' html[lang="en"] .th-only { display: none !important; }'
      + ' #stage img[tabindex]:focus-visible, #stage [role=img][tabindex]:focus-visible { outline: 4px solid #650093; outline-offset: 4px; border-radius: 12px; }';
    document.head.appendChild(st); }
  /* per-screen wording: the same English line can be voiced differently on two screens, so the text follows that screen's recording.
     window.TDWI_SEC = { screenId: { "English source": { en: "shown in English", th: "shown in Thai" } } } */
  const SEC = window.TDWI_SEC || {}, NK = s => s.replace(/\s+/g, " ").trim().replace(/[\s.!?…:;,]+$/, "").toLowerCase();
  const SECN = {}; Object.keys(SEC).forEach(id => { SECN[id] = {}; Object.keys(SEC[id]).forEach(k => { SECN[id][NK(k)] = SEC[id][k]; }); });
  const secOf = n => { const e = n && (n.nodeType === 1 ? n : n.parentElement), s = e && e.closest("#stage section"); return s ? s.id : ""; };
  const ovr = (src, n) => { const m = SECN[secOf(n)]; return m ? m[NK(strip(src))] : null; };

  function player() { let w = window; for (let i = 0; i < 6; i++) { try { if (typeof w.GetPlayer === "function") return w.GetPlayer(); } catch (e) {} if (w === w.parent) break; w = w.parent; } return null; }

  /* translate one string (keeps its leading/trailing spaces) */
  function tr(src, n) {
    const m = src.match(/^(\s*)([\s\S]*?)(\s*)$/), o = m[2].trim() && ovr(m[2], n);
    if (o) return m[1] + (lang === "th" && o.th ? o.th : o.en || strip(m[2])) + m[3];
    const core = strip(m[2]);
    if (!core || lang === "en" || !HAS_AZ.test(core) || HAS_TH.test(core)) return m[1] + core + m[3];
    const t = T.th(m[2].trim()) || T.th(core);
    if (t) return m[1] + t + m[3];
    MISS.add(core); return m[1] + core + m[3];
  }

  /* originals are kept so the page can switch back and forth */
  const ORIG = new WeakMap(), ATTR = ["aria-label", "placeholder", "title", "alt"], AORIG = new WeakMap();
  let busy = false;
  function doText(n) {
    let o = ORIG.get(n);
    if (o === undefined || (n.data !== o.out)) { o = { src: n.data, out: null }; ORIG.set(n, o); }   // page changed the text: that is the new source
    const out = tr(o.src, n); o.out = out; if (n.data !== out) n.data = out;
  }
  function doAttrs(e) {
    let map = AORIG.get(e); if (!map) { map = {}; AORIG.set(e, map); }
    ATTR.forEach(a => { if (!e.hasAttribute(a)) return; const cur = e.getAttribute(a), rec = map[a];
      if (!rec || cur !== rec.out) map[a] = { src: cur, out: null };
      const out = tr(map[a].src, e); map[a].out = out; if (cur !== out) e.setAttribute(a, out); });
  }
  function focImg(e) {
    if (!e.matches("img[alt], [role=img][aria-label]") || e.hasAttribute("tabindex") || !(e.getAttribute("alt") || e.getAttribute("aria-label") || "").trim()) return;
    if (e.closest("button, a, [role=button], [aria-hidden='true']")) return;
    e.tabIndex = 0; if (e.tagName === "IMG") e.setAttribute("role", "img"); }
  /* the read-aloud always works from the English source, then voices and captions it in the language chosen for each */
  window.__srcOf = n => { const o = ORIG.get(n); if (!o || n.data !== o.out) return n.data; const ov = ovr(o.src, n); return ov && ov.en ? ov.en : o.src; };
  window.__srcAttr = (e, a) => { const map = AORIG.get(e), r = map && map[a], cur = e.getAttribute(a); return r && cur === r.out ? r.src : cur; };
  window.__secTh = s => { const m = SECN[(document.querySelector("#stage section.on") || {}).id]; if (!m) return null; const k = NK(s);
    const hit = m[k] || Object.values(m).find(v => v.en && NK(v.en) === k); return hit && hit.th || null; };
  function apply(root) {
    if (!root) return; busy = true;
    try {
      if (root.nodeType === 3) { if (!root.parentElement || !root.parentElement.closest("script,style")) doText(root); return; }
      if (root.nodeType !== 1) return;
      if (root.matches("script,style")) return;
      doAttrs(root); focImg(root);
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); let x;
      while ((x = w.nextNode())) {
        if (x.nodeType === 1) { if (x.matches("script,style")) continue; doAttrs(x); focImg(x); }
        else if (x.data.trim() && !x.parentElement.closest("script,style")) doText(x);
      }
    } finally { busy = false; }
  }
  const ROOTS = () => [stage, document.getElementById("live")].filter(Boolean);
  function applyAll() { document.documentElement.lang = lang === "th" ? L2 : "en"; ROOTS().forEach(apply); }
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
  const setEnd = () => { endS.textContent = lang === "th" ? (T.th("End of screen") || "End of screen") : "End of screen"; }; setEnd(); setInterval(setEnd, 1000);
  /* Arrow keys and W/A/S/D move focus to the nearest item in that direction (W = up, A = left, S = down, D = right).
     Inside a radio group the keys keep the group's own behaviour. Ignored while typing. */
  const typing = n => n && (n.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(n.tagName));
  const DIRS = { arrowup: [0, -1], w: [0, -1], arrowdown: [0, 1], s: [0, 1], arrowleft: [-1, 0], a: [-1, 0], arrowright: [1, 0], d: [1, 0] };
  const ARROW = { w: "ArrowUp", s: "ArrowDown", a: "ArrowLeft", d: "ArrowRight" };
  function nearest(from, list, [dx, dy]) {
    const c = r => [r.left + r.width / 2, r.top + r.height / 2], [x0, y0] = c(from.getBoundingClientRect()); let best = null, bs = Infinity;
    list.forEach(n => { if (n === from) return; const [x, y] = c(n.getBoundingClientRect()), along = (x - x0) * dx + (y - y0) * dy, side = Math.abs((x - x0) * dy) + Math.abs((y - y0) * dx);
      if (along <= 1) return; const sc = along + side * 2; if (sc < bs) { bs = sc; best = n; } });
    return best; }
  addEventListener("keydown", e => {
    if (e.altKey || e.ctrlKey || e.metaKey || !e.isTrusted || typing(document.activeElement)) return;
    const k = (e.key || "").toLowerCase(), d = DIRS[k]; if (!d) return;
    const a = document.activeElement, rg = a && a.closest && a.closest("[role=radiogroup]");
    if (rg) { if (ARROW[k]) { e.preventDefault(); a.dispatchEvent(new KeyboardEvent("keydown", { key: ARROW[k], bubbles: true, cancelable: true })); } return; }   // the group moves itself
    const list = order(scope()); if (!list.length) return;
    e.preventDefault(); e.stopPropagation();
    const t = list.includes(a) ? nearest(a, list, d) : list[0]; if (t) t.focus();
  }, true);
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
