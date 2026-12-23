import { useState } from "react";
import { RotateCcw, RotateCw } from "lucide-react";
import data from "../app/profile";

const towers = data.towers;
const n = Math.max(2, Math.ceil(Math.sqrt(towers.length))),
  peak = Math.max(1, ...towers.map((t) => t.value));
const step = 315 / n;

export function City() {
  const [angle, turn] = useState(38);
  const [index, select] = useState(0);
  const radians = (angle * Math.PI) / 180;
  const c = Math.cos(radians),
    s = Math.sin(radians);
  const project = (x: number, y: number, z = 0) => [
    250 + (x * c - y * s) * step,
    258 + (x * s + y * c) * step * 0.41 - z,
  ];
  const points = (pairs: number[][]) =>
    pairs.map((p) => p.map((n) => n.toFixed(2)).join(",")).join(" ");
  const unit = data.live ? "contributions" : "lines changed";
  if (!towers.length) return <p>No activity recorded for this period.</p>;
  return (
    <div className="city panel">
      <div className="skyline">
        <svg
          viewBox="0 0 500 375"
          role="img"
          aria-label="Contribution city. Select a tower using the menu for exact counts."
        >
          <defs>
            <pattern
              id="windows"
              width="5"
              height="5"
              patternUnits="userSpaceOnUse"
            >
              <rect
                x=".5"
                y="1"
                width="3"
                height="1.4"
                fill="#decaab"
                opacity=".55"
              />
            </pattern>
          </defs>
          {Array.from({ length: n + 1 }, (_, i) => (
            <g key={i} stroke="#5b6454" strokeWidth=".9">
              {[0, 1].map((a) => (
                <polyline
                  key={a}
                  points={points(
                    [-n / 2, n / 2].map((t) =>
                      a ? project(t, i - n / 2) : project(i - n / 2, t),
                    ),
                  )}
                />
              ))}
            </g>
          ))}
          {towers
            .map(({ label, value }, i) => {
              const x = (i % n) - (n - 1) / 2,
                y = Math.floor(i / n) - (n - 1) / 2;
              const ratio = Math.log1p(value) / Math.log1p(peak);
              const h = 8 + ratio * 132,
                col =
                  i === index
                    ? "#f7d8aa"
                    : ratio > 0.65
                      ? "#d9ac78"
                      : ratio > 0.38
                        ? "#a4ad8d"
                        : "#78866e";
              const corners = [
                [-1, -1],
                [1, -1],
                [1, 1],
                [-1, 1],
              ].map(([a, b]) => project(x + a * 0.39, y + b * 0.39));
              const roof = corners.map(([x, y]) => [x, y - h]);
              return {
                depth: project(x, y)[1],
                node: (
                  <g
                    key={label}
                    onPointerEnter={() => select(i)}
                    onClick={() => select(i)}
                    style={{ cursor: "pointer" }}
                  >
                    {corners.map(([x, y], j) => {
                      const k = (j + 1) % 4;
                      if (x < corners[k][0]) return null;
                      const face = points([
                        [x, y],
                        corners[k],
                        roof[k],
                        roof[j],
                      ]);
                      return (
                        <g key={j}>
                          <polygon
                            points={face}
                            fill={j % 2 ? "#353f32" : "#4b5943"}
                            stroke={col}
                            strokeWidth=".5"
                          />
                          <polygon points={face} fill="url(#windows)" />
                        </g>
                      );
                    })}
                    <polygon
                      points={points(roof)}
                      fill={col}
                      stroke="#e9dbc7"
                      strokeWidth=".65"
                    />
                  </g>
                ),
              };
            })
            .sort((a, b) => a.depth - b.depth)
            .map((t) => t.node)}
        </svg>
        <div className="rotate flex gap-2">
          {[-1, 1].map((v) => (
            <button
              className="icon"
              key={v}
              aria-label={"Rotate " + (v < 0 ? "left" : "right")}
              onClick={() => turn((a) => a + v * 15)}
            >
              {v < 0 ? <RotateCcw size={17} /> : <RotateCw size={17} />}
            </button>
          ))}
        </div>
      </div>
      <div className="inspector">
        <div className="eyebrow">Tower inspector</div>
        <h3>
          {towers[index].value.toLocaleString("en-US")} <small>{unit}</small>
        </h3>
        <select
          aria-label="Tower"
          value={index}
          onChange={(e) => select(+e.target.value)}
        >
          {towers.map((t, i) => (
            <option value={i} key={t.label}>
              {t.label}
            </option>
          ))}
        </select>
        <p>
          Each tower represents one{" "}
          {data.live ? "active day" : "authored commit"}. Height tracks {unit}{" "}
          on a logarithmic scale.
        </p>
      </div>
    </div>
  );
}
