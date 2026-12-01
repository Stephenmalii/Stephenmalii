import React from "react";
import {
  AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring,
  staticFile, useCurrentFrame, useVideoConfig,
} from "remotion";

export type Caption = { text: string; start: number; end: number; style?: "normal" | "accent" | "strike" };
export type Sfx = { file: string; at: number; volume?: number };
export type Card = { label: string; sub?: string; start: number; end: number };
export type EditPlan = {
  fps?: number;
  durationSec?: number;
  video?: string;            // file in public/ (already cut, already 60 fps)
  hook?: { text: string; end: number };
  captions?: Caption[];      // short phrases, one fixed position
  cards?: Card[];            // "illustrate this concept" slots; captions hide while a card is up
  sfx?: Sfx[];               // on the exact frame a motion starts
  accent?: string;
  font?: string;
};

export const defaultPlan: EditPlan = { durationSec: 5, hook: { text: "Your hook here", end: 2 } };

const sec = (s: number, fps: number) => Math.round(s * fps);

const Hook: React.FC<{ text: string; accent: string; font: string }> = ({ text, accent, font }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 180 } });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: 260 }}>
      <div style={{
        fontFamily: font, fontWeight: 800, fontSize: 92, lineHeight: 1.05, color: "white",
        textAlign: "center", maxWidth: 900, letterSpacing: -2,
        transform: `scale(${0.85 + 0.15 * pop})`, opacity: pop,
        textShadow: "0 6px 30px rgba(0,0,0,0.45)",
      }}>
        {text}
        <div style={{ height: 10, width: interpolate(pop, [0, 1], [0, 360]), background: accent, margin: "22px auto 0", borderRadius: 6 }} />
      </div>
    </AbsoluteFill>
  );
};

const CaptionLine: React.FC<{ c: Caption; accent: string; font: string }> = ({ c, accent, font }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 18, stiffness: 260 } });
  const strike = interpolate(frame, [4, 16], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const big = c.style === "accent";
  return (
    // Fixed position for the whole video (Ola: "one fixed position"), lower third, clear of the face.
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 520 }}>
      <span style={{
        position: "relative", fontFamily: font, fontWeight: 800,
        fontSize: big ? 104 : 76, color: big ? accent : "white",
        textTransform: "uppercase", letterSpacing: -1,
        transform: `translateY(${(1 - inP) * 24}px)`, opacity: inP,
        WebkitTextStroke: big ? undefined : "2px rgba(0,0,0,0.65)",
        textShadow: "0 4px 18px rgba(0,0,0,0.5)",
      }}>
        {c.text}
        {c.style === "strike" && (
          <span style={{ position: "absolute", left: 0, top: "52%", height: 12, width: `${strike}%`, background: "#E5322D", borderRadius: 6 }} />
        )}
      </span>
    </AbsoluteFill>
  );
};

const ConceptCard: React.FC<{ card: Card; accent: string; font: string }> = ({ card, accent, font }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 15 } });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 380 }}>
      <div style={{
        background: "rgba(16,16,20,0.92)", borderRadius: 36, padding: "44px 56px", width: 820,
        transform: `translateY(${(1 - s) * 160}px) scale(${0.9 + 0.1 * s})`, opacity: s,
        boxShadow: "0 24px 60px rgba(0,0,0,0.45)", fontFamily: font, color: "white",
      }}>
        <div style={{ fontSize: 30, color: accent, fontWeight: 700, letterSpacing: 4 }}>CONCEPT</div>
        <div style={{ fontSize: 72, fontWeight: 800, marginTop: 8 }}>{card.label}</div>
        {card.sub && <div style={{ fontSize: 38, opacity: 0.8, marginTop: 12 }}>{card.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

export const Edit: React.FC<EditPlan> = (p) => {
  const { fps } = useVideoConfig();
  const accent = p.accent ?? "#FF7A1A";
  const font = p.font ?? "Inter, 'DejaVu Sans', Helvetica, Arial, sans-serif";
  const cards = p.cards ?? [];
  // "One thing at a time": drop a caption while a concept card explains that moment.
  const covered = (c: Caption) => cards.some((k) => c.start < k.end && c.end > k.start);
  return (
    <AbsoluteFill style={{ backgroundColor: "#111" }}>
      {p.video ? (
        <OffthreadVideo src={staticFile(p.video)} />
      ) : (
        <AbsoluteFill style={{ background: "linear-gradient(160deg,#2b3a55,#6b4f3a)" }} />
      )}
      {p.hook && (
        <Sequence durationInFrames={sec(p.hook.end, fps)} name="hook">
          <Hook text={p.hook.text} accent={accent} font={font} />
        </Sequence>
      )}
      {(p.captions ?? []).filter((c) => !covered(c)).map((c, i) => (
        <Sequence key={`c${i}`} from={sec(c.start, fps)} durationInFrames={Math.max(1, sec(c.end - c.start, fps))} name={`cap:${c.text}`}>
          <CaptionLine c={c} accent={accent} font={font} />
        </Sequence>
      ))}
      {cards.map((k, i) => (
        <Sequence key={`k${i}`} from={sec(k.start, fps)} durationInFrames={sec(k.end - k.start, fps)} name={`card:${k.label}`}>
          <ConceptCard card={k} accent={accent} font={font} />
        </Sequence>
      ))}
      {(p.sfx ?? []).map((s, i) => (
        <Sequence key={`s${i}`} from={sec(s.at, fps)} name={`sfx:${s.file}`}>
          <Audio src={staticFile(s.file)} volume={s.volume ?? 0.5} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
