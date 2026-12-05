#!/usr/bin/env node
/* operate_ui.js - headless "operate every control" smoke test using jsdom (verification-ladder rung 3-lite).
 *
 * Usage:  node scripts/operate_ui.js <file.html> [--json]
 * Needs:  jsdom  (npm i jsdom  - install anywhere; set NODE_PATH or run from a folder that has node_modules)
 * What it does: loads the page with scripts enabled and all network blocked; records console errors, uncaught
 * exceptions and network attempts; fills text inputs with Persian/edge/XSS-probe values; clicks every button,
 * [role=button], summary and same-page link; checks that each click either changed the DOM, opened a dialog,
 * triggered a download stub, or is reported as "no observable effect"; verifies the XSS probe was not turned into markup.
 * What it cannot do: layout, CSS, real keyboard/focus behaviour, canvas, real downloads, real browsers, screen readers.
 * Exit 1 on any HIGH finding (exception, network attempt, XSS probe executed).
 */
"use strict";
const fs = require("fs"), path = require("path");
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require("jsdom")); }
catch (e) { console.error("jsdom not found. Install with: npm i jsdom (then run with NODE_PATH pointing at its node_modules)"); process.exit(3); }

const file = process.argv[2], asJson = process.argv.includes("--json");
if (!file) { console.error("usage: node scripts/operate_ui.js <file.html> [--json]"); process.exit(2); }
const findings = [], add = (sev, msg) => findings.push({ sev, msg });
const html = fs.readFileSync(file, "utf8");
const errors = [], net = [], downloads = [], dialogs = [];

const vc = new VirtualConsole();
vc.on("jsdomError", e => { const m = (e.detail && e.detail.message) || e.message; if (!/^Uncaught/.test(m)) errors.push("jsdomError: " + m); });
vc.on("error", (...a) => errors.push("console.error: " + a.join(" ")));

const dom = new JSDOM(html, {
  runScripts: "dangerously", pretendToBeVisual: true, virtualConsole: vc, url: "file://" + path.resolve(file),
  beforeParse(w) {
    w.alert = m => dialogs.push("alert:" + m); w.confirm = m => (dialogs.push("confirm:" + m), true); w.prompt = m => (dialogs.push("prompt:" + m), "");
    w.print = () => dialogs.push("print");
    w.fetch = (u) => { net.push("fetch " + u); return Promise.reject(new Error("network blocked by operate_ui")); };
    const X = function () { this.open = (m, u) => net.push("xhr " + u); this.send = () => {}; this.setRequestHeader = () => {}; };
    w.XMLHttpRequest = X;
    w.URL.createObjectURL = b => { downloads.push(b && b.type + " " + (b.size || 0) + "B"); return "blob:stub"; };
    w.URL.revokeObjectURL = () => {};
    w.HTMLAnchorElement.prototype.click = function () { if (this.download) downloads.push("download=" + this.download); else HTMLElementClick.call(this); };
    const HTMLElementClick = w.HTMLElement.prototype.click;
    w.addEventListener("error", e => errors.push("uncaught: " + e.message));
    w.addEventListener("unhandledrejection", e => errors.push("unhandledrejection: " + (e.reason && e.reason.message || e.reason)));
    w.matchMedia = w.matchMedia || (q => ({ matches: false, media: q, addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {} }));
    w.scrollTo = () => {}; w.HTMLElement.prototype.scrollIntoView = () => {};
  }
});
const w = dom.window, d = w.document;

function label(el) {
  return (el.id ? "#" + el.id : "") || (el.getAttribute("aria-label") || el.textContent || el.className || el.tagName).toString().trim().replace(/\s+/g, " ").slice(0, 40) || el.tagName;
}
const snap = () => d.body.innerHTML + "|" + JSON.stringify([...d.querySelectorAll("input,select,textarea")].map(i => i.value));   // full-content compare so re-ordering counts as an effect

setTimeout(() => {
  // 1. fill inputs with hostile / Persian values
  const PROBE = '<img src=x onerror="window.__xss=1">';
  const inputs = [...d.querySelectorAll("input:not([type=hidden]):not([type=file]):not([type=checkbox]):not([type=radio]),textarea")];
  const values = [PROBE, "علي كتاب ۱۲۳", "", "9".repeat(60)];
  const fire = (el, t) => el.dispatchEvent(new w.Event(t, { bubbles: true }));
  inputs.forEach(el => {
    values.forEach(v => { try { el.value = v; fire(el, "input"); fire(el, "change"); } catch (e) { add("HIGH", `input ${label(el)} threw on value '${v.slice(0, 15)}': ${e.message}`); } });
  });
  d.querySelectorAll("select").forEach(s => [...s.options].forEach(o => { try { s.value = o.value; fire(s, "change"); } catch (e) { add("HIGH", `select ${label(s)} threw: ${e.message}`); } }));
  if (inputs.length) { inputs[0].value = PROBE; fire(inputs[0], "input"); fire(inputs[0], "change"); }

  // 2. operate controls
  const controls = [...d.querySelectorAll("button, [role=button], summary, a[href^='#'], input[type=button], input[type=submit], input[type=checkbox], input[type=radio]")]
    .filter(el => !el.disabled && el.getAttribute("aria-disabled") !== "true");
  const noEffect = [];
  controls.forEach(el => {
    const before = snap(), nBefore = net.length, dBefore = downloads.length + dialogs.length;
    try { el.click(); } catch (e) { add("HIGH", `click on ${label(el)} threw: ${e.message}`); return; }
    const changed = snap() !== before || downloads.length + dialogs.length !== dBefore || net.length !== nBefore;
    if (!changed) noEffect.push(label(el));
  });
  // sortable headers etc.
  d.querySelectorAll("th[role=columnheader], th[data-sort], th button").forEach(el => { try { el.click(); } catch (e) { add("HIGH", `sort click ${label(el)} threw: ${e.message}`); } });

  setTimeout(() => {
    errors.forEach(e => add("HIGH", "runtime error: " + e));
    [...new Set(net)].forEach(n => add("HIGH", "network attempt (blocked): " + n));
    if (w.__xss) add("HIGH", "XSS probe EXECUTED (onerror ran): untrusted input is inserted as markup");
    else if (d.querySelector("img[src='x']")) add("HIGH", "XSS probe was inserted as an <img> element: untrusted input reaches innerHTML");
    noEffect.forEach(n => add("MEDIUM", `control '${n}' produced no observable DOM/download/dialog effect (may be a legitimate no-op; operate manually to confirm)`));
    if (!controls.length) add("INFO", "no interactive controls found");
    const summary = { file, controls: controls.length, inputs: inputs.length, downloads, dialogs: dialogs.slice(0, 5), network: [...new Set(net)] };
    if (asJson) console.log(JSON.stringify({ summary, findings }, null, 1));
    else {
      findings.sort((a, b) => ({ HIGH: 0, MEDIUM: 1, INFO: 2 }[a.sev] - { HIGH: 0, MEDIUM: 1, INFO: 2 }[b.sev]));
      findings.forEach(f => console.log(`${f.sev.padEnd(6)} ${file}:0: ${f.msg}`));
      console.log(`\noperated ${controls.length} control(s), filled ${inputs.length} input(s); downloads stubbed: ${downloads.length}; dialogs: ${dialogs.length}`);
      console.log(`${findings.filter(f => f.sev === "HIGH").length} HIGH finding(s). jsdom smoke test: no layout, no real keyboard/focus, no real browser.`);
    }
    process.exit(findings.some(f => f.sev === "HIGH") ? 1 : 0);
  }, 150);
}, 100);
