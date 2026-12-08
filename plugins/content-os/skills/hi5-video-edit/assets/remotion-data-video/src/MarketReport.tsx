import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { look } from "./look";

export type Stat = { label: string; value: number; format: "money" | "number" | "percent"; change?: number };
export type MarketProps = {
  area: string; month: string; changeLabel?: string; source: string; agent: string; disclosure: string; stats: Stat[];
};

export const FPS = 30;
const TITLE = 3 * FPS;
const PER_STAT = Math.round(3.5 * FPS);
const END = 4 * FPS;
export const marketLength = (p: MarketProps) => TITLE + p.stats.length * PER_STAT + END;

const fmt = (v: number, f: Stat["format"]) =>
  f === "money" ? "$" + Math.round(v).toLocaleString("en-US")
  : f === "percent" ? v.toFixed(1) + "%"
  : Math.round(v).toLocaleString("en-US");

const Rise: React.FC<{ children: React.ReactNode; delay?: number }> = ({ children, delay = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 200 } });
  return <div style={{ opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>{children}</div>;
};

const StatScene: React.FC<{ stat: Stat; changeLabel: string }> = ({ stat, changeLabel }) => {
  const frame = useCurrentFrame();
  const count = interpolate(frame, [6, 40], [0, stat.value], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const ch = stat.change;
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 30 }}>
      <Rise><div style={{ font: `500 56px ${look.fontBody}`, color: look.muted }}>{stat.label}</div></Rise>
      <div style={{ font: `800 180px ${look.fontHead}`, color: look.text }}>{fmt(count, stat.format)}</div>
      {ch !== undefined && (
        <Rise delay={30}>
          <div style={{ font: `700 52px ${look.fontBody}`, color: ch >= 0 ? look.up : look.down }}>
            {ch >= 0 ? "▲" : "▼"} {Math.abs(ch).toFixed(1)}% {changeLabel}
          </div>
        </Rise>
      )}
    </AbsoluteFill>
  );
};

export const MarketReport: React.FC<MarketProps> = (p) => (
  <AbsoluteFill style={{ background: look.brand }}>
    <Sequence durationInFrames={TITLE}>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 24 }}>
        <Rise><div style={{ font: `800 120px ${look.fontHead}`, color: look.text }}>{p.area}</div></Rise>
        <Rise delay={8}><div style={{ font: `700 64px ${look.fontBody}`, color: look.accent }}>Market report, {p.month}</div></Rise>
      </AbsoluteFill>
    </Sequence>
    {p.stats.map((s, i) => (
      <Sequence key={i} from={TITLE + i * PER_STAT} durationInFrames={PER_STAT}>
        <StatScene stat={s} changeLabel={p.changeLabel ?? "from last year"} />
      </Sequence>
    ))}
    <Sequence from={TITLE + p.stats.length * PER_STAT} durationInFrames={END}>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 28 }}>
        <Rise><div style={{ font: `800 80px ${look.fontHead}`, color: look.text }}>{p.agent}</div></Rise>
        <div style={{ position: "absolute", bottom: 60, left: 120, right: 120, textAlign: "center",
                      font: `500 30px ${look.fontBody}`, color: look.muted }}>
          Source: {p.source}, {p.month}. {p.disclosure}
        </div>
      </AbsoluteFill>
    </Sequence>
    {/* the source stays on screen the whole time */}
    <div style={{ position: "absolute", top: 40, right: 60, font: `500 28px ${look.fontBody}`, color: look.muted }}>
      Source: {p.source}
    </div>
  </AbsoluteFill>
);
