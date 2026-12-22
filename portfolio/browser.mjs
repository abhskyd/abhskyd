import assert from "node:assert/strict";
import { chromium } from "playwright";
import { AxeBuilder } from "@axe-core/playwright";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { readFileSync } from "node:fs";
const browser = await chromium.launch();
try {
  for (const width of [375, 1440]) {
    const context = await browser.newContext({
      viewport: { width, height: 900 },
      reducedMotion: width < 600 ? "reduce" : "no-preference",
    });
    const page = await context.newPage();
    const errors = [];
    page.on("pageerror", (error) => errors.push(error));
    await page.goto(pathToFileURL(resolve("../NEXUS.html")).href);
    await page.locator("h1").waitFor();
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map((img) => img.decode()));
    });
    assert.ok(
      await page.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth,
      ),
    );
    await page.keyboard.press("Control+k");
    await page.getByRole("dialog").waitFor();
    await page.keyboard.press("Escape");
    await page.getByRole("button", { name: "Terminal", exact: true }).click();
    await page.locator("#prompt").fill("whoami");
    await page.keyboard.press("Enter");
    await page
      .getByRole("log")
      .getByText(/Abhishek/)
      .waitFor();
    const audit = await new AxeBuilder({ page }).analyze();
    assert.deepEqual(
      audit.violations
        .filter((v) => ["critical", "serious"].includes(v.impact))
        .map((v) => v.id),
      [],
    );
    assert.deepEqual(errors, []);
    await page.setContent(readFileSync("../assets/hero/nexus.svg", "utf8"));
    const moving = await page
      .locator(".spin")
      .evaluate((el) => getComputedStyle(el).animationName);
    assert.equal(moving, width < 600 ? "none" : "spin");
    await context.close();
  }
} finally {
  await browser.close();
}
