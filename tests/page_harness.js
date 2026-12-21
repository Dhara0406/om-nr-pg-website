// Runs js/theme.js or js/locations.js against a stub DOM and prints the result as JSON.
// Usage: node page_harness.js theme <theme.js> '{"stored": "dark"|null, "prefersDark": bool, "clicks": n, "storageThrows": bool}'
//        node page_harness.js tabs  <locations.js> '{"click": index}'
const fs = require("fs");
const vm = require("vm");

const [, , mode, scriptPath, scenarioJson] = process.argv;
const scenario = JSON.parse(scenarioJson);

function el(attrs = {}) {
  return {
    attributes: { ...attrs }, listeners: {}, hidden: false, dataset: {}, textContent: "",
    getAttribute(n) { return n in this.attributes ? this.attributes[n] : null; },
    setAttribute(n, v) { this.attributes[n] = String(v); },
    addEventListener(t, fn) { this.listeners[t] = fn; },
    focus() {},
  };
}

function run(context) {
  vm.createContext(context);
  vm.runInContext(fs.readFileSync(scriptPath, "utf8"), context);
  (context.__ready || []).forEach((fn) => fn());
}

if (mode === "theme") {
  const store = {};
  if (scenario.stored) store["omnrpg-theme"] = scenario.stored;
  const html = el();
  const toggle = el({ "aria-label": "" });
  const context = {
    __ready: [],
    localStorage: {
      getItem: (k) => { if (scenario.storageThrows) throw new Error("blocked"); return k in store ? store[k] : null; },
      setItem: (k, v) => { if (scenario.storageThrows) throw new Error("blocked"); store[k] = v; },
    },
    matchMedia: (q) => ({ matches: q.includes("dark") && Boolean(scenario.prefersDark) }),
  };
  context.window = context;
  context.document = {
    documentElement: html,
    readyState: "loading",
    getElementById: (id) => (id === "theme-toggle" ? toggle : null),
    addEventListener: (t, fn) => { if (t === "DOMContentLoaded") context.__ready.push(fn); },
  };
  run(context);
  const initial = html.dataset.theme;
  for (let i = 0; i < (scenario.clicks || 0); i++) toggle.listeners.click({ preventDefault() {} });
  console.log(JSON.stringify({
    initial, theme: html.dataset.theme, stored: store["omnrpg-theme"] || null,
    label: toggle.getAttribute("aria-label"), pressed: toggle.getAttribute("aria-pressed"),
  }));
} else if (mode === "tabs") {
  const tabs = [el({ role: "tab", "aria-selected": "true", "aria-controls": "loc-memnagar" }),
                el({ role: "tab", "aria-selected": "false", "aria-controls": "loc-ghatlodia" })];
  const panels = { "loc-memnagar": el({ role: "tabpanel" }), "loc-ghatlodia": el({ role: "tabpanel" }) };
  panels["loc-ghatlodia"].hidden = false; // without JS both panels show
  const context = { __ready: [] };
  context.window = context;
  context.document = {
    readyState: "loading",
    querySelectorAll: (sel) => (sel.includes("tab") ? tabs : []),
    getElementById: (id) => panels[id] || null,
    addEventListener: (t, fn) => { if (t === "DOMContentLoaded") context.__ready.push(fn); },
  };
  run(context);
  const afterInit = { memnagar: panels["loc-memnagar"].hidden, ghatlodia: panels["loc-ghatlodia"].hidden };
  if (scenario.click !== undefined) tabs[scenario.click].listeners.click({ preventDefault() {} });
  console.log(JSON.stringify({
    afterInit,
    hidden: { memnagar: panels["loc-memnagar"].hidden, ghatlodia: panels["loc-ghatlodia"].hidden },
    selected: tabs.map((t) => t.getAttribute("aria-selected")),
  }));
}
