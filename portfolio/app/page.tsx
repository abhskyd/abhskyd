"use client";
import { useRef, useEffect, useState } from "react";
import {
  AnimatePresence,
  motion,
  useReducedMotion,
  useInView,
} from "framer-motion";
import {
  ArrowDown,
  ArrowUpRight,
  ChevronLeft,
  ChevronRight,
  Command,
  Terminal,
  Pause,
  Play,
} from "lucide-react";
import dynamic from "next/dynamic";
import { CommandDialog } from "../components/ui/command";
import { Console } from "../components/Console";
import { City } from "../components/City";
import data from "./profile";

const Field = dynamic(() => import("../components/Field"), { ssr: false });
declare global {
  interface Window {
    NEXUS_PREVIEW?: Record<string, string>;
  }
}
const asset = (file: string) =>
  (typeof window !== "undefined" && window.NEXUS_PREVIEW?.[file]) ||
  (process.env.NEXT_PUBLIC_BASE_PATH || "") + "/" + file + ".svg";
const profile = "https://github.com/abhskyd";
const sections = ["Projects", "Activity", "Terminal"];
const go = (id: string) => {
  document.getElementById(id)?.scrollIntoView();
  if (id === "terminal")
    document.getElementById("prompt")?.focus({ preventScroll: true });
};

function Projects({ paused }: { paused: boolean }) {
  const [idx, set] = useState(0);
  const p = data.projects[idx] as (typeof data.projects)[number] & {
    demo?: string;
  };
  if (!p)
    return <a href={profile + "?tab=repositories"}>Browse repositories ↗</a>;
  return (
    <div className="work panel">
      <div className="tabs flex flex-wrap gap-2">
        {data.projects.map((item, i) => (
          <button
            key={item.name}
            aria-pressed={idx === i}
            onClick={() => set(i)}
          >
            {item.title}
          </button>
        ))}
      </div>
      <AnimatePresence mode="wait" initial={false}>
        <motion.article
          key={p.name}
          initial={paused ? false : { opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0 }}
          transition={{ duration: paused ? 0 : 0.21 }}
        >
          <div className="projectInfo">
            <div className="eyebrow">
              0{idx + 1} &nbsp; / &nbsp; {p.stat}
            </div>
            <h3>{p.title}</h3>
            <p>{p.detail}</p>
            <div className="stack">{p.stack.join("   /   ")}</div>
            <div className="flex gap-5 flex-wrap">
              <a className="inline" href={p.url}>
                Repository <ArrowUpRight size={16} />
              </a>
              {p.demo && (
                <a className="inline" href={p.demo}>
                  Visit website <ArrowUpRight size={16} />
                </a>
              )}
            </div>
          </div>
          <div className="art">
            <img alt="" width="400" height="300" src={asset(p.art)} />
            <span>{p.status}</span>
          </div>
        </motion.article>
      </AnimatePresence>
    </div>
  );
}

function Analytics() {
  const [daily, set] = useState(false);
  const series = daily ? Object.values(data.days) : data.series;
  const [selection, point] = useState(0);
  const max = Math.max(...series, 1);
  const path = series
    .map(
      (v, i) =>
        ((i * 500) / Math.max(1, series.length - 1)).toFixed(2) +
        "," +
        (116 - (110 * v) / max).toFixed(2),
    )
    .join(" ");
  const total = data.languages.reduce((a, b) => a + b.value, 0);
  const metric = data.metrics as Record<string, number>;
  const labels = [
    [data.unit, data.total],
    ["Active days", data.active],
    [data.live ? "Public repos" : "Repositories", data.count],
    ...(data.live
      ? [
          ["Public PRs", metric.prs],
          ["Stars", data.stars],
          ["Commit contributions", metric.commits],
        ]
      : []),
  ];
  const date = Object.keys(data.days)[
    daily ? selection : data.live ? selection * 7 : Math.floor(selection / 24)
  ];
  const stamp = daily
    ? date
    : data.live
      ? "Week from " + date
      : date + " · " + String(selection % 24).padStart(2, "0") + ":00 IST";
  return (
    <>
      <div className="numbers">
        {labels.map(([label, n]) => (
          <div className="panel" key={label}>
            <strong>{n}</strong>
            <span>{label}</span>
          </div>
        ))}
      </div>
      <div className="charts">
        <div className="panel">
          <div className="flex justify-between items-center gap-2">
            <h3>{data.unit}</h3>
            <button
              className="period"
              onClick={() => {
                point(0);
                set(!daily);
              }}
            >
              {daily ? "Daily" : data.live ? "Weekly" : "Hourly"} ⇄
            </button>
          </div>
          <svg
            viewBox="0 0 500 125"
            aria-label={data.unit + " over time"}
            role="img"
            onPointerMove={(e) => {
              const rect = e.currentTarget.getBoundingClientRect();
              point(
                Math.max(
                  0,
                  Math.min(
                    series.length - 1,
                    Math.round(
                      ((e.clientX - rect.left) * (series.length - 1)) /
                        rect.width,
                    ),
                  ),
                ),
              );
            }}
          >
            <defs>
              <linearGradient id="fill" x2="0" y2="1">
                <stop stopColor="#00F5FF" stopOpacity=".36" />
                <stop offset="1" stopColor="#00F5FF" stopOpacity="0" />
              </linearGradient>
            </defs>
            <polygon fill="url(#fill)" points={"0,116 " + path + " 500,116"} />
            <polyline
              fill="none"
              points={path}
              stroke="#00F5FF"
              strokeWidth="2"
            />
            <circle
              r="4"
              fill="white"
              cx={(selection * 500) / Math.max(series.length - 1, 1)}
              cy={116 - (110 * series[selection]) / max}
            />
          </svg>
          <div className="flex items-center justify-between gap-2">
            <button
              className="icon"
              disabled={!selection}
              aria-label="Previous period"
              onClick={() => point(selection - 1)}
            >
              <ChevronLeft size={15} />
            </button>
            <output>
              {stamp} · {series[selection]}
            </output>
            <button
              className="icon"
              disabled={selection === series.length - 1}
              aria-label="Next period"
              onClick={() => point(selection + 1)}
            >
              <ChevronRight size={15} />
            </button>
          </div>
        </div>
        <div className="panel languages">
          <h3>
            {data.live
              ? "Primary language by repository"
              : "Source bytes by language"}
          </h3>
          {data.languages.map((l) => (
            <div className="language" key={l.name}>
              <span>{l.name}</span>
              <div>
                <i style={{ width: (l.value * 100) / total + "%" }} />
              </div>
              {((l.value * 100) / total).toFixed(1)}%
            </div>
          ))}
        </div>
      </div>
    </>
  );
}

export default function Home() {
  const [show, toggle] = useState(false);
  const [manual, pause] = useState(false);
  const [gpu, enable] = useState(false);
  const root = useRef<HTMLElement>(null),
    hero = useRef<HTMLDivElement>(null);
  const visible = useInView(hero);
  const preference = useReducedMotion();
  const [mounted, setMounted] = useState(false);
  const reduced = mounted && preference;
  useEffect(() => setMounted(true), []);
  const paused = manual || !!reduced;
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        toggle((v) => !v);
      }
    };
    window.addEventListener("keydown", key);
    if (
      window.matchMedia("(min-width: 800px)").matches &&
      !window.matchMedia("(prefers-reduced-motion: reduce)").matches
    ) {
      try {
        const gl = document.createElement("canvas").getContext("webgl2");
        enable(!!gl);
        gl?.getExtension("WEBGL_lose_context")?.loseContext();
      } catch {}
    }
    return () => window.removeEventListener("keydown", key);
  }, []);
  useEffect(() => {
    if (!mounted || paused) return;
    let dispose: (() => void) | undefined,
      active = true;
    Promise.all([import("gsap"), import("gsap/ScrollTrigger")]).then(
      ([{ gsap }, { ScrollTrigger }]) => {
        if (!active) return;
        gsap.registerPlugin(ScrollTrigger);
        const context = gsap.context(() => {
          gsap.fromTo(
            ".horizon",
            { y: 0 },
            {
              y: 65,
              scrollTrigger: {
                trigger: ".intro",
                start: "top top",
                end: "bottom top",
                scrub: true,
              },
            },
          );
          gsap.utils.toArray<HTMLElement>(".chapter").forEach((el) =>
            gsap.from(el, {
              y: 18,
              opacity: 0.42,
              duration: 0.55,
              scrollTrigger: { trigger: el, start: "top 92%", once: true },
            }),
          );
        }, root);
        dispose = () => context.revert();
      },
    );
    return () => {
      active = false;
      dispose?.();
    };
  }, [mounted, paused]);
  return (
    <main
      ref={root}
      className={paused ? "paused" : ""}
      onPointerMove={(e) => {
        if (paused || e.pointerType !== "mouse") return;
        root.current?.style.setProperty("--x", e.clientX + "px");
        root.current?.style.setProperty("--y", e.clientY + "px");
      }}
    >
      <a href="#projects" className="skip">
        Skip to projects
      </a>
      <div className="boot" aria-hidden="true">
        <img src={asset("mark")} width="64" height="64" alt="" />
        NEXUS &nbsp; / &nbsp; INITIALIZING
      </div>
      <header>
        <div className="wrap flex items-center justify-between">
          <a className="brand" href="#home">
            <img src={asset("mark")} alt="" width="39" height="39" />
            NEXUS
          </a>
          <nav>
            {sections.map((s) => (
              <a href={"#" + s.toLowerCase()} key={s}>
                {s}
              </a>
            ))}
          </nav>
          <div className="flex items-center gap-2">
            {!reduced && (
              <button
                aria-label={manual ? "Resume motion" : "Pause motion"}
                className="icon"
                onClick={() => pause((v) => !v)}
              >
                {manual ? <Play size={15} /> : <Pause size={15} />}
              </button>
            )}
            <button
              aria-label="Open commands"
              className="icon command"
              onClick={() => toggle(true)}
            >
              <Command size={15} /> K
            </button>
          </div>
        </div>
      </header>
      <div className="wrap">
        <div className="intro" id="home" ref={hero}>
          <div className="lead">
            <div className="eyebrow flex items-center gap-3">
              <i className="signal" />
              Software developer
            </div>
            <h1>
              Abhishek
              <br />
              <span>Yadav</span>
              <b>.</b>
            </h1>
            <p>
              I build terminal tools and web interfaces for people who think in
              keyboard shortcuts.
            </p>
            <div className="actions flex gap-3 flex-wrap">
              <a href="#projects" className="primary">
                Explore projects <ArrowDown size={17} />
              </a>
              <button className="secondary" onClick={() => go("terminal")}>
                <Terminal size={17} /> Terminal
              </button>
            </div>
          </div>
          <div className="horizon" aria-hidden="true">
            <img
              src={asset(manual ? "still" : "horizon")}
              alt=""
              width="800"
              height="800"
            />
            {gpu && !paused && visible && (
              <div className="field">
                <Field />
              </div>
            )}
          </div>
        </div>
        <div className="folio flex justify-between">
          <span>01 &nbsp; / &nbsp; SINGULARITY 1.0</span>
          <span>ABHISHEK &nbsp; // &nbsp; NEXUS</span>
        </div>
        <section id="projects">
          <div className="chapter">
            <div className="eyebrow">02 &nbsp; / &nbsp; Project universe</div>
            <h2>Selected work</h2>
          </div>
          <Projects paused={paused} />
        </section>
        <section id="activity">
          <div className="chapter">
            <div className="eyebrow">03 &nbsp; / &nbsp; Activity</div>
            <h2>Contribution city</h2>
            <p>
              {data.scope}
              {data.live ? "" : " · Three main branches"}
            </p>
          </div>
          <City />
          <Analytics />
        </section>
        <section id="terminal">
          <div className="chapter">
            <div className="eyebrow">04 &nbsp; / &nbsp; Interactive shell</div>
            <h2>Terminal</h2>
          </div>
          <Console />
        </section>
        <footer className="flex justify-between gap-4">
          <a href="#home">Back to top ↑</a>
          <a href={profile}>GitHub / @abhskyd ↗</a>
        </footer>
      </div>
      <CommandDialog
        open={show}
        onOpenChange={toggle}
        actions={{
          Home: () => go("home"),
          "Selected work": () => go("projects"),
          "Contribution city": () => go("activity"),
          "Open terminal": () => go("terminal"),
          "GitHub profile": () => location.assign(profile),
        }}
      />
    </main>
  );
}
