// Bundle the same React tree as a file:// preview. No server, CDN or GitHub token.
import { build } from "esbuild";
import { readFileSync as read, writeFileSync, readdirSync } from "node:fs";
const raw = (file) => read(file, "utf8");
const uri = (file, mime) =>
  "data:" + mime + ";base64," + read(file).toString("base64");
const base = "out/_next/static/css/";
const css = readdirSync(base)
  .filter((f) => f.endsWith(".css"))
  .map((f) => raw(base + f))
  .join("\n")
  .replace(
    /url\(([^)]*\.woff2)\)/g,
    (_, path) => "url(" + uri("out" + path, "font/woff2") + ")",
  );
const tree = raw("out/index.html");
const classes = tree.match(/<html[^>]*class="([^"]+)"/)[1];
const assets = Object.fromEntries(
  readdirSync("public")
    .filter((f) => f.endsWith(".svg"))
    .map((f) => [f.slice(0, -4), uri("public/" + f, "image/svg+xml")]),
);
const result = await build({
  stdin: {
    contents: `import {createRoot} from 'react-dom/client';import Home from './app/page';createRoot(document.getElementById('app')).render(<Home/>);`,
    loader: "tsx",
    resolveDir: process.cwd(),
  },
  bundle: true,
  write: false,
  format: "iife",
  minify: true,
  jsx: "automatic",
  target: "es2022",
  define: {
    "process.env.NODE_ENV": '"production"',
    "process.env.NEXT_PUBLIC_BASE_PATH": '""',
    "process.env": "{}",
    "window.NEXUS_PREVIEW": JSON.stringify(assets),
  },
});
const script = result.outputFiles[0].text.replace(/<\/script/gi, "<\\/script");
writeFileSync(
  "../NEXUS.html",
  `<!doctype html><html lang="en" class="${classes}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Abhishek Yadav | Software Developer</title><link rel="icon" href="${assets.mark}"><style>${css}</style><div id="app"></div><script>${script}</script></html>`,
);
