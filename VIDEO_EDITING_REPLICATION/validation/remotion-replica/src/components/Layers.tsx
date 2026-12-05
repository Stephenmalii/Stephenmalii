import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
export const Mesh: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: `radial-gradient(circle at ${40 + Math.sin(f / 55) * 12}% 38%, ${theme.color.hero}99, transparent 55%), radial-gradient(circle at ${62 + Math.cos(f / 70) * 12}% 72%, ${theme.color.accent}55, transparent 50%), ${theme.color.base}`}} />;
};
export const Finish: React.FC = () => {
  const f = useCurrentFrame();
  const grain = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;
  return <>
    <AbsoluteFill style={{background: theme.color.hero, mixBlendMode: 'soft-light', opacity: 0.2}} />
    <AbsoluteFill style={{backgroundImage: grain, backgroundPosition: `${(f * 7) % 220}px ${(f * 13) % 220}px`, opacity: 0.06, mixBlendMode: 'overlay'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 56%, rgba(0,0,0,0.3) 100%)'}} />
  </>;
};
export const Words: React.FC<{text: string; start: number; size: number; heroIndex?: number; exitAt?: number}> = ({text, start, size, heroIndex = -1, exitAt}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const out = exitAt === undefined ? 0 : interpolate(f, [exitAt, exitAt + 10], [0, 1], {...theme.clamp, easing: theme.ease.in});
  return <div style={{display: 'flex', gap: size * 0.28, flexWrap: 'wrap', justifyContent: 'center', opacity: 1 - out, transform: `translateY(${-30 * out}px)`}}>
    {text.split(' ').map((w, i) => {
      const p = spring({frame: f - start - i * 3, fps, config: theme.spring.smooth});
      return <span key={i} style={{fontFamily: theme.font.display, fontWeight: 800, fontSize: size, letterSpacing: '-0.03em', lineHeight: 1.05, color: i === heroIndex ? theme.color.hero : theme.color.text, opacity: p, transform: `translateY(${interpolate(p, [0, 1], [40, 0], theme.clamp)}px) scale(${interpolate(p, [0, 1], [0.94, 1], theme.clamp)})`, textShadow: '0 10px 40px rgba(0,0,0,.5)'}}>{w}</span>;
    })}
  </div>;
};
