"use client";

import { useEffect, useState } from "react";
import {
  ArrowDown,
  ArrowRight,
  ArrowUpRight,
  Box,
  Braces,
  ChevronLeft,
  ChevronRight,
  Command,
  Cpu,
  Github,
  Globe2,
  Network,
  Terminal,
  Folder,
  FileCode2,
  Search,
} from "lucide-react";
import { CommandDialog } from "../components/ui/command";
import { Console } from "../components/Console";
import { City } from "../components/City";
import data from "./profile";

const github = "https://github.com/" + data.login;
const interests = [
  {
    name: "AI",
    title: "Artificial intelligence",
    icon: Network,
    description:
      "Exploring how models reason, use tools, and interact with the software around them.",
    topics: "Models / agents / inference",
  },
  {
    name: "Web",
    title: "The web",
    icon: Globe2,
    description:
      "Building thoughtful interfaces and understanding what happens between the browser and the backend.",
    topics: "Interfaces / APIs / architecture",
  },
  {
    name: "Systems",
    title: "Systems engineering",
    icon: Cpu,
    description:
      "Understanding software close to the machine, with a focus on performance, concurrency, and developer tools.",
    topics: "Rust / runtimes / terminals",
  },
  {
    name: "Blockchain",
    title: "Blockchain",
    icon: Box,
    description:
      "Exploring decentralized infrastructure, cryptography, and how distributed networks establish trust.",
    topics: "Protocols / cryptography / networks",
  },
];

function go(id: string) {
  document.getElementById(id)?.scrollIntoView();
  if (id === "terminal")
    document.getElementById("prompt")?.focus({ preventScroll: true });
}

function InterestMap() {
  const [active, select] = useState(2);
  const chosen = interests[active];
  return (
    <div className="atlas" aria-label="Explore my interests">
      <div className="atlas-head">
        <span>
          <span className="live-dot" /> Areas of interest
        </span>
        <span>SELECT A TOPIC</span>
      </div>
      <div className="map">
        <div className="map-grid" aria-hidden="true" />
        <div className="orbit orbit-outer" aria-hidden="true" />
        <div className="orbit orbit-middle" aria-hidden="true" />
        <div className="orbit orbit-inner" aria-hidden="true" />
        <div className="map-axis axis-x" aria-hidden="true" />
        <div className="map-axis axis-y" aria-hidden="true" />
        {interests.map(({ name, icon: Icon }, i) => (
          <div
            key={name}
            className={`map-branch branch-${i} ${active === i ? "branch-active" : ""}`}
          >
            <span className="branch-line" aria-hidden="true" />
            <button
              className="map-node"
              aria-pressed={active === i}
              onClick={() => select(i)}
            >
              <Icon size={22} strokeWidth={1.5} />
              <span>{name}</span>
            </button>
          </div>
        ))}
        <div className="map-center" aria-hidden="true">
          <span>
            A<span>.</span>Y
          </span>
          <small>SOFTWARE</small>
        </div>
      </div>
      <div className="atlas-detail" aria-live="polite">
        <div className="detail-title">
          <h2>{chosen.title}</h2>
          <span>0{active + 1} / 04</span>
        </div>
        <p>{chosen.description}</p>
        <div className="atlas-topics">{chosen.topics}</div>
      </div>
    </div>
  );
}

function ProjectPreview({ name }: { name: string }) {
  if (name === "finder")
    return (
      <div className="preview-window finder-preview" aria-hidden="true">
        <div className="window-bar">
          <span className="window-dots">
            <i />
            <i />
            <i />
          </span>
          <span>finder — ~/projects</span>
          <span>⌘</span>
        </div>
        <div className="finder-panes">
          <div className="file-list">
            <div className="preview-path">~/projects/finder</div>
            <div className="file-row">
              <Folder size={14} /> .github/
            </div>
            <div className="file-row selected">
              <Folder size={14} /> src/ <span>›</span>
            </div>
            <div className="file-row">
              <FileCode2 size={14} /> Cargo.toml
            </div>
            <div className="file-row">
              <FileCode2 size={14} /> README.md
            </div>
            <div className="file-row">
              <FileCode2 size={14} /> LICENSE
            </div>
          </div>
          <div className="file-content">
            <span className="preview-path">src/</span>
            <div className="file-row">
              <FileCode2 size={14} /> main.rs
            </div>
            <div className="code-lines">
              <i />
              <i />
              <i />
              <i />
              <i />
            </div>
            <span className="preview-note">ASYNC PREVIEW</span>
          </div>
        </div>
        <div className="window-search">
          <Search size={13} /> Fuzzy search <span>↵ Open</span>
        </div>
        <div className="window-status">
          <span>● main</span>
          <span>Rust · TUI</span>
        </div>
      </div>
    );
  if (name === "abhskyd.github.io")
    return (
      <div className="preview-window shell-preview" aria-hidden="true">
        <div className="window-bar">
          <span className="window-dots">
            <i />
            <i />
            <i />
          </span>
          <span>abhskyd.github.io</span>
          <span>⌘</span>
        </div>
        <div className="shell-body">
          <span className="shell-muted">Welcome to my terminal.</span>
          <p>
            <span>$</span> whoami
          </p>
          <strong>Abhishek Yadav</strong>
          <p>
            <span>$</span> help
          </p>
          <span className="shell-muted">
            projects &nbsp; about &nbsp; github
          </span>
          <p>
            <span>$</span> <i className="cursor-block" />
          </p>
        </div>
      </div>
    );
  if (name !== "homebrew-tap") return null;
  return (
    <div className="preview-window shell-preview" aria-hidden="true">
      <div className="window-bar">
        <span className="window-dots">
          <i />
          <i />
          <i />
        </span>
        <span>macOS / Linux</span>
        <span>⌘</span>
      </div>
      <div className="shell-body">
        <span className="shell-muted"># Install Finder with Homebrew</span>
        <p>
          <span>$</span> brew tap abhskyd/tap
        </p>
        <p>
          <span>$</span> brew install finder
        </p>
        <div className="install-line">
          <span>✓</span> Apple Silicon package
        </div>
        <div className="install-line">
          <span>✓</span> Source build support
        </div>
      </div>
    </div>
  );
}

function Projects() {
  const [index, select] = useState(0);
  const project = data.projects[index];
  if (!project)
    return <a href={github + "?tab=repositories"}>Browse repositories ↗</a>;
  return (
    <div className="work">
      <div className="tabs" aria-label="Featured repositories">
        {data.projects.map((item, i) => (
          <button
            key={item.name}
            aria-pressed={index === i}
            onClick={() => select(i)}
          >
            <span className="tab-index">0{i + 1}</span>
            <span>{item.title}</span>
            <ArrowUpRight size={17} />
          </button>
        ))}
      </div>
      <article className="project" key={project.name}>
        <div className="projectInfo">
          <div className="project-meta">
            <span>
              {project.name === "finder"
                ? "Systems / developer tools"
                : project.name === "abhskyd.github.io"
                  ? "Web / interface"
                  : project.name === "homebrew-tap"
                    ? "Tooling / distribution"
                    : "Open source project"}
            </span>
          </div>
          <h3>{project.title}</h3>
          <p>{project.detail}</p>
          <div className="stack">
            {project.stack.map((tech) => (
              <span key={tech}>{tech}</span>
            ))}
          </div>
          <div className="project-links">
            <a className="inline" href={project.url}>
              <Github size={17} /> View source <ArrowUpRight size={15} />
            </a>
            {project.demo && (
              <a className="inline" href={project.demo}>
                Live site <ArrowUpRight size={15} />
              </a>
            )}
          </div>
        </div>
        <div className="project-visual">
          <div className="visual-label">
            <span>{project.title}</span>
            <span>INTERFACE ILLUSTRATION</span>
          </div>
          <ProjectPreview name={project.name} />
          <div className="visual-bottom">
            <span>{project.architecture}</span>
          </div>
        </div>
      </article>
    </div>
  );
}

function Analytics() {
  const [daily, setDaily] = useState(false);
  const [selection, point] = useState(0);
  const series = daily ? Object.values(data.days) : data.series;
  const max = Math.max(...series, 1);
  const total = data.languages.reduce((a, b) => a + b.value, 0);
  const date = Object.keys(data.days)[
    daily ? selection : data.live ? selection * 7 : Math.floor(selection / 24)
  ];
  const stamp = daily
    ? date
    : data.live
      ? "Week from " + date
      : date + " · " + String(selection % 24).padStart(2, "0") + ":00 IST";
  const labels = [
    [data.unit, data.total],
    ["Active days", data.active],
    [data.live ? "Public repos" : "Repositories", data.count],
    ...(data.live
      ? [
          ["Stars", data.stars ?? 0],
          ["Public PRs", data.metrics.prs ?? 0],
          ["Commit contributions", data.metrics.commits ?? 0],
        ]
      : []),
  ];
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
        <div className="panel chart-panel">
          <div className="flex justify-between items-center gap-2">
            <h3>{data.unit} over time</h3>
            <button
              className="period"
              onClick={() => {
                point(0);
                setDaily(!daily);
              }}
            >
              {daily ? "Daily" : data.live ? "Weekly" : "Hourly"} ⇄
            </button>
          </div>
          <div
            className="bar-chart"
            style={{ gap: series.length > 100 ? 0 : undefined }}
            role="img"
            aria-label={data.unit + " over time"}
            onPointerMove={(e) => {
              const rect = e.currentTarget.getBoundingClientRect();
              point(
                Math.max(
                  0,
                  Math.min(
                    series.length - 1,
                    Math.floor(
                      ((e.clientX - rect.left) / rect.width) * series.length,
                    ),
                  ),
                ),
              );
            }}
          >
            {series.map((value, i) => (
              <div
                key={i}
                className={i === selection ? "bar-selected" : ""}
                style={{ height: `${Math.max(3, (value / max) * 100)}%` }}
              />
            ))}
          </div>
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
          {data.languages.map((language) => (
            <div className="language" key={language.name}>
              <span>{language.name}</span>
              <div>
                <i
                  style={{
                    width: (total ? (language.value * 100) / total : 0) + "%",
                  }}
                />
              </div>
              <span>
                {(total ? (language.value * 100) / total : 0).toFixed(1)}%
              </span>
            </div>
          ))}
        </div>
      </div>
    </>
  );
}

export default function Home() {
  const [show, toggle] = useState(false);
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        toggle((value) => !value);
      }
    };
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  }, []);
  return (
    <main id="home">
      <a href="#projects" className="skip">
        Skip to projects
      </a>
      <header>
        <div className="wrap nav-wrap">
          <a className="brand" href="#home" aria-label="Abhishek Yadav home">
            <span className="brand-mark">
              ay<span>.</span>
            </span>
            <span className="brand-name">Abhishek Yadav</span>
          </a>
          <nav aria-label="Main navigation">
            <a href="#projects">Work</a>
            <a href="#about">About</a>
            <a href="#activity">Activity</a>
          </nav>
          <div className="header-actions">
            <button
              className="icon command"
              aria-label="Open commands"
              onClick={() => toggle(true)}
            >
              <Command size={15} /> K
            </button>
            <a
              className="github-link"
              href={github}
              aria-label="GitHub profile"
            >
              <Github size={17} />
              <span>GitHub</span>
              <ArrowUpRight size={14} />
            </a>
          </div>
        </div>
      </header>
      <div className="wrap">
        <section className="intro" aria-label="Introduction">
          <div className="lead">
            <div className="eyebrow">
              <span className="orange-dot" /> SOFTWARE DEVELOPER{" "}
              <span className="eyebrow-divider" /> @abhskyd
            </div>
            <h1>
              Abhishek
              <br />
              Yadav<span>.</span>
            </h1>
            <p className="statement">
              I build software from
              <br className="desktop-break" /> the inside out.
            </p>
            <p className="intro-copy">
              Interested in AI, the web, systems engineering, and blockchain. I
              like understanding how things work, then making them work better.
            </p>
            <div className="actions">
              <a href="#projects" className="primary">
                Explore my work <ArrowDown size={17} />
              </a>
              <button className="secondary" onClick={() => go("terminal")}>
                <Terminal size={18} /> Terminal
              </button>
            </div>
          </div>
          <InterestMap />
        </section>
        <div className="hero-foot">
          <span>
            <Braces size={18} /> Open source developer tools
          </span>
          <a href="#projects">
            Selected repositories <ArrowDown size={14} />
          </a>
        </div>
        <section id="projects" className="section">
          <div className="section-heading">
            <div>
              <div className="section-label">OPEN SOURCE</div>
              <h2>
                Selected work<span>.</span>
              </h2>
            </div>
            <a className="text-link" href={github + "?tab=repositories"}>
              All repositories <ArrowUpRight size={16} />
            </a>
          </div>
          <Projects />
        </section>
        <section id="about" className="about section">
          <div className="about-heading">
            <div className="section-label">ABOUT ME</div>
            <h2>
              What I’m
              <br /> exploring<span>.</span>
            </h2>
          </div>
          <div className="about-content">
            <p>
              I'm Abhishek, a developer who enjoys working across the stack,
              from low-level tooling to interactive web experiences. I'm drawn
              to the parts of software where performance, design, and useful
              abstractions meet.
            </p>
            <p>I’m currently exploring these four areas.</p>
            <div className="interest-list">
              {interests.map(({ name, topics, icon: Icon }) => (
                <div key={name}>
                  <Icon size={20} strokeWidth={1.6} />
                  <strong>{name}</strong>
                  <span>{topics}</span>
                </div>
              ))}
            </div>
          </div>
        </section>
        <section id="activity" className="section">
          <div className="section-heading">
            <div>
              <div className="section-label">GITHUB ACTIVITY</div>
              <h2>
                Behind the code<span>.</span>
              </h2>
              <p className="section-note">
                {data.scope}
                {!data.live && " · Three featured repositories"}
              </p>
            </div>
            <a
              className="text-link"
              href={github + "#js-contribution-activity"}
            >
              View on GitHub <ArrowUpRight size={16} />
            </a>
          </div>
          <City />
          <Analytics />
        </section>
        <section id="terminal" className="section terminal-section">
          <div className="terminal-intro">
            <div className="section-label">INTERACTIVE SHELL</div>
            <h2>
              Prefer a<br /> terminal<span>?</span>
            </h2>
            <p>
              Type <code>help</code> to explore the portfolio from a little
              command line.
            </p>
          </div>
          <Console />
        </section>
        <footer>
          <div>
            <span className="brand-mark">
              ay<span>.</span>
            </span>
            <p>Abhishek Yadav</p>
          </div>
          <div className="footer-links">
            <a href={github}>
              GitHub <ArrowUpRight size={15} />
            </a>
            <a href="#home">
              Back to top <ArrowRight size={15} />
            </a>
          </div>
        </footer>
      </div>
      <CommandDialog
        open={show}
        onOpenChange={toggle}
        actions={{
          Home: () => go("home"),
          "Selected work": () => go("projects"),
          About: () => go("about"),
          Activity: () => go("activity"),
          "Open terminal": () => go("terminal"),
          "GitHub profile": () => location.assign(github),
        }}
      />
    </main>
  );
}
