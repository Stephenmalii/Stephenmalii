import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Mesh, Finish, Words} from '../components/Layers';
// 3s logo sting: mark-in -> wordmark -> tagline -> breathe
export const Intro: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const m = spring({frame: f, fps, config: theme.spring.bouncy});
  const rays = 12;
  return <AbsoluteFill>
    <Mesh />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 40}}>
      <div style={{width: 160, height: 160, position: 'relative', transform: `scale(${m * (1 + Math.sin(f / 22) * 0.015)}) rotate(${interpolate(m, [0, 1], [-120, 0])}deg)`, filter: `drop-shadow(0 0 24px ${theme.color.hero})`}}>
        {Array.from({length: rays}).map((_, i) => {
          const r = spring({frame: f - 4 - i * 1.2, fps, config: theme.spring.smooth});
          return <div key={i} style={{position: 'absolute', left: 74, top: 0, width: 12, height: 80, borderRadius: 6, background: theme.color.hero, transformOrigin: '6px 80px', transform: `rotate(${(360 / rays) * i}deg) scaleY(${r})`}} />;
        })}
      </div>
      <Words text="Studio Replica" start={18} size={130} heroIndex={1} />
      <div style={{fontFamily: theme.font.display, fontWeight: 500, fontSize: 42, color: theme.color.dim, opacity: interpolate(f, [45, 60], [0, 1], {...theme.clamp, easing: theme.ease.out}), transform: `translateY(${interpolate(f, [45, 60], [20, 0], {...theme.clamp, easing: theme.ease.out})}px)`}}>motion graphics pipeline test</div>
    </AbsoluteFill>
    <Finish />
  </AbsoluteFill>;
};
