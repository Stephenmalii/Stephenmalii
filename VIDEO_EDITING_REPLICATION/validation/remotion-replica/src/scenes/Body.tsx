import React from 'react';
import {AbsoluteFill, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Finish, Words} from '../components/Layers';
// footage layer (Ken Burns) + kinetic headline + lower-third caption
export const Body: React.FC = () => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const s = interpolate(f, [0, 270], [1, 1.08], {...theme.clamp, easing: theme.ease.inOut});
  const card = interpolate(f, [130, 150], [0, 1], {...theme.clamp, easing: theme.ease.out});
  return <AbsoluteFill style={{background: theme.color.base}}>
    <AbsoluteFill style={{transform: `scale(${s}) translateX(${interpolate(f, [0, 270], [0, -30], theme.clamp)}px)`, filter: 'brightness(0.38) saturate(0.6)'}}>
      <OffthreadVideo src={staticFile('footage.mp4')} muted />
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, transparent 22%, rgba(10,10,15,.72) 40%, rgba(10,10,15,.72) 60%, transparent 78%)'}} />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: 140}}>
      <Words text="Assembled automatically" start={8} size={120} heroIndex={1} exitAt={115} />
    </AbsoluteFill>
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: 140}}>
      <Words text="Music. Motion. Sound." start={135} size={120} heroIndex={1} exitAt={durationInFrames - 12} />
    </AbsoluteFill>
    <div style={{position: 'absolute', left: 120, bottom: 110, padding: '18px 30px', borderRadius: 18, background: 'rgba(10,10,15,.72)', fontFamily: theme.font.display, fontSize: 34, fontWeight: 500, color: theme.color.text, opacity: card, transform: `translateX(${interpolate(card, [0, 1], [-40, 0])}px)`}}>footage layer · OffthreadVideo · Ken Burns</div>
    <Finish />
  </AbsoluteFill>;
};
