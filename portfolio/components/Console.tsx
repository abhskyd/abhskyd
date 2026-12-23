import { useEffect, useRef, useState } from "react";
import { TerminalSquare } from "lucide-react";
import data from "../app/profile";

export function Console() {
  const [input, edit] = useState("");
  const [log, setLog] = useState(["Type help for commands."]);
  const history = useRef<string[]>([]),
    pos = useRef(0),
    screen = useRef<HTMLDivElement>(null);
  const commands: Record<string, string> = {
    help: "whoami · interests · projects · stack · activity · github · clear",
    whoami: "Abhishek Yadav / @abhskyd / Software developer",
    interests: "AI / web / systems engineering / blockchain",
    projects:
      data.projects.map((p) => p.title + "   " + p.url).join("\n") ||
      "No featured repositories.",
    stack: data.projects.flatMap((p) => p.stack).join(" / "),
    activity: data.total + " " + data.unit.toLowerCase() + " · " + data.scope,
    github: "https://github.com/abhskyd",
  };
  useEffect(() => {
    if (screen.current) screen.current.scrollTop = screen.current.scrollHeight;
  }, [log]);
  return (
    <form
      className="console panel"
      onSubmit={(e) => {
        e.preventDefault();
        const cmd = input.trim().toLowerCase();
        if (!cmd) return;
        history.current.push(cmd);
        pos.current = history.current.length;
        setLog(
          cmd === "clear"
            ? []
            : [
                ...log.slice(-40),
                "$ " + cmd,
                Object.hasOwn(commands, cmd)
                  ? commands[cmd]
                  : "Unknown command. Try help.",
              ],
        );
        edit("");
      }}
    >
      <div className="flex items-center gap-3 px-6 py-4 border-b border-white/10">
        <TerminalSquare size={17} />
        Terminal
      </div>
      <div
        className="log"
        ref={screen}
        role="log"
        aria-label="Command output"
        tabIndex={0}
      >
        {log.map((l, i) => (
          <div key={i} className={l.startsWith("$") ? "accent" : ""}>
            {l}
          </div>
        ))}
      </div>
      <label className="flex gap-3 px-6 pb-6 accent">
        $
        <input
          aria-label="Terminal command"
          id="prompt"
          autoComplete="off"
          autoCapitalize="off"
          spellCheck={false}
          maxLength={120}
          value={input}
          onChange={(e) => edit(e.target.value)}
          placeholder="Type a command"
          onKeyDown={(e) => {
            if (["ArrowUp", "ArrowDown"].includes(e.key)) {
              e.preventDefault();
              pos.current = Math.max(
                0,
                Math.min(
                  history.current.length,
                  pos.current + (e.key === "ArrowUp" ? -1 : 1),
                ),
              );
              edit(history.current[pos.current] || "");
            }
          }}
        />
      </label>
    </form>
  );
}
