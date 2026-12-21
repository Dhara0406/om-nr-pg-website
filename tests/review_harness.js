// Runs js/review.js against a stub DOM and prints what happened, as JSON.
// Usage: node review_harness.js <path-to-review.js> <scenario-json>
// scenario: { text: string, clipboard: "ok" | "missing" | "reject" | "needs-focus", execCommand?: bool }
// "needs-focus" models Chromium on phones: writeText fails once the new tab has taken focus.
const fs = require("fs");
const vm = require("vm");

const [, , scriptPath, scenarioJson] = process.argv;
const scenario = JSON.parse(scenarioJson);
const events = [];

function el(id, props = {}) {
  return {
    id, textContent: "", value: "", listeners: {},
    addEventListener(type, fn) { this.listeners[type] = fn; },
    ...props,
  };
}
const elements = {
  "review-text": el("review-text", { value: scenario.text, select() { events.push(["select"]); } }),
  "review-btn": el("review-btn"),
  "review-status": el("review-status"),
};

let focused = true;
let clipboard;
if (scenario.clipboard === "ok") {
  clipboard = { writeText: (t) => { events.push(["clipboard", t]); return Promise.resolve(); } };
} else if (scenario.clipboard === "needs-focus") {
  clipboard = { writeText: (t) => {
    if (!focused) { events.push(["clipboard-attempt"]); return Promise.reject(new Error("Document is not focused")); }
    events.push(["clipboard", t]); return Promise.resolve();
  } };
} else if (scenario.clipboard === "reject") {
  clipboard = { writeText: () => { events.push(["clipboard-attempt"]); return Promise.reject(new Error("denied")); } };
}

const context = {
  document: {
    getElementById: (id) => elements[id] || null, readyState: "complete", addEventListener() {},
    execCommand: (cmd) => { events.push(["execCommand", cmd]); return Boolean(scenario.execCommand); },
  },
  // Real browsers return null from window.open when "noopener" is passed.
  window: { open: (url, target, features) => { events.push(["open", url, target, features || ""]); focused = false; return null; } },
  navigator: clipboard ? { clipboard } : {},
  console,
};
context.window.navigator = context.navigator;
vm.createContext(context);
vm.runInContext(fs.readFileSync(scriptPath, "utf8"), context);

const click = elements["review-btn"].listeners.click;
if (!click) { console.log(JSON.stringify({ error: "no click handler" })); process.exit(0); }
const ret = click({ preventDefault() { events.push(["preventDefault"]); } });
events.push(["handler-returned"]);
Promise.resolve(ret).then(() => new Promise((r) => setTimeout(r, 20))).then(() => {
  console.log(JSON.stringify({
    events,
    status: elements["review-status"].textContent,
    reviewUrl: vm.runInContext("typeof REVIEW_URL === 'undefined' ? null : REVIEW_URL", context),
  }));
});
