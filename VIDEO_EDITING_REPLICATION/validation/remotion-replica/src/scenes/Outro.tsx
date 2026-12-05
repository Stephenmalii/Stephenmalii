import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Mesh, Finish, Words} from '../components/Layers';
export const Outro: React.FC = () => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const pill = spring({frame: f - 20, fps, config: theme.spring.bouncy});
  const out = interpolate(f, [durationInFrames - 12, durationInFrames], [1, 0], {...theme.clamp, easing: theme.ease.in});
  return <AbsoluteFill style={{opacity: out}}>
    <Mesh />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 48}}>
      <Words text="Replication verified" start={4} size={120} heroIndex={1} />
      <div style={{padding: '20px 44px', borderRadius: 999, background: theme.color.hero, fontFamily: theme.font.display, fontWeight: 700, fontSize: 44, color: theme.color.text, transform: `scale(${pill * (1 + Math.sin(f / 22) * 0.015)})`, boxShadow: `0 0 ${30 + Math.sin(f / 10) * 10}px ${theme.color.hero}`}}>Thanks for watching</div>
    </AbsoluteFill>
    <Finish />
  </AbsoluteFill>;
};
