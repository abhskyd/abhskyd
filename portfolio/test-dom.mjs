import { JSDOM, VirtualConsole } from "jsdom";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
const errors = [];
const vc = new VirtualConsole();
vc.on("jsdomError", (err) => errors.push(err));
vc.on("error", (err) => errors.push(err));
const data = JSON.parse(readFileSync("app/data.json", "utf8"));
const dom = new JSDOM(readFileSync("../NEXUS.html", "utf8"), {
  runScripts: "dangerously",
  pretendToBeVisual: true,
  virtualConsole: vc,
  beforeParse(w) {
    w.matchMedia = (query) => ({
      matches: query.includes("reduce"),
      addListener() {},
      removeListener() {},
      addEventListener() {},
      removeEventListener() {},
    });
    w.IntersectionObserver = w.ResizeObserver = class {
      observe() {}
      disconnect() {}
      unobserve() {}
    };
    w.HTMLElement.prototype.scrollIntoView = () => {};
    w.HTMLElement.prototype.scrollTo = () => {};
    w.TextEncoder = TextEncoder;
    w.TextDecoder = TextDecoder;
  },
});
const w = dom.window,
  doc = w.document;
const wait = async () => {
  await new Promise((r) => setTimeout(r, 130));
  if (errors.length) throw errors[0];
};
const get = (s) => {
  let el = doc.querySelector(s);
  assert.ok(el, s);
  return el;
};
try {
  await wait();
  assert.ok(get("h1").textContent.includes("Abhishek"));
  get('.map-node[aria-pressed="false"]').click();
  await wait();
  assert.equal(get(".detail-title h2").textContent, "Artificial intelligence");
  for (const img of doc.images)
    assert.ok(img.src.startsWith("data:image/svg+xml"));
  if (data.projects.length > 1) {
    get(".tabs button:nth-child(2)").click();
    await wait();
    assert.equal(get("article h3").textContent, data.projects[1].title);
  }
  if (data.towers.length > 1) {
    const before = get(".skyline polygon").getAttribute("points");
    get('[aria-label="Rotate right"]').click();
    await wait();
    assert.notEqual(get(".skyline polygon").getAttribute("points"), before);
    const select = get("select");
    select.value = "1";
    select.dispatchEvent(new w.Event("change", { bubbles: true }));
    await wait();
    assert.ok(
      get(".inspector h3").textContent.includes(
        data.towers[1].value.toLocaleString("en-US"),
      ),
    );
  }
  get(".period").click();
  await wait();
  assert.ok(get(".period").textContent.includes("Daily"));
  get('[aria-label="Next period"]').click();
  await wait();
  assert.ok(get("output").textContent.includes(Object.keys(data.days)[1]));
  const input = get("#prompt");
  for (const cmd of ["whoami", "projects", "unknown", "clear", "activity"]) {
    Object.getOwnPropertyDescriptor(
      w.HTMLInputElement.prototype,
      "value",
    ).set.call(input, cmd);
    input.dispatchEvent(new w.Event("input", { bubbles: true }));
    await wait();
    get("form").dispatchEvent(
      new w.Event("submit", { bubbles: true, cancelable: true }),
    );
    await wait();
    assert.ok(
      get(".log").textContent.includes(
        {
          whoami: "Abhishek",
          projects: data.projects[0]?.title ?? "No featured",
          unknown: "Unknown command",
          clear: "",
          activity: data.scope,
        }[cmd],
      ),
    );
  }
  w.dispatchEvent(new w.KeyboardEvent("keydown", { key: "k", ctrlKey: true }));
  await wait();
  get('[role="dialog"]');
  get('[aria-label="Close commands"]').click();
  await wait();
  assert.equal(doc.querySelector('[role="dialog"]'), null);
  console.log("DOM interactions passed");
} catch (e) {
  console.error(
    String(e.stack || e).slice(0, 1200),
    errors.map((e) => String(e).slice(0, 200)),
  );
  process.exitCode = 1;
} finally {
  dom.window.close();
}
