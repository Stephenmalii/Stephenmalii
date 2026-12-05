import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useVideoConfig} from 'remotion';
import {TransitionSeries, linearTiming, springTiming} from '@remotion/transitions';
import {slide} from '@remotion/transitions/slide';
import {fade} from '@remotion/transitions/fade';
import {Intro} from './scenes/Intro';
import {Body} from './scenes/Body';
import {Outro} from './scenes/Outro';
export const INTRO = 90, BODY = 270, OUTRO = 90, T = 12;
export const TOTAL = INTRO + BODY + OUTRO - 2 * T; // 426
const VO1 = INTRO - T + 8, VO2 = INTRO - T + 140; // narration start frames
export const Video: React.FC = () => {
  const {fps} = useVideoConfig();
  const vo = (f: number) => (f >= VO1 && f < VO1 + 4.0 * fps) || (f >= VO2 && f < VO2 + 3.2 * fps);
  // music: fade in, duck under narration, fade out
  const music = (f: number) => {
    const fadeIn = interpolate(f, [0, 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const fadeOut = interpolate(f, [TOTAL - 30, TOTAL], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return (vo(f) ? 0.12 : 0.3) * fadeIn * fadeOut;
  };
  return <AbsoluteFill>
    <TransitionSeries>
      <TransitionSeries.Sequence durationInFrames={INTRO}><Intro /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={slide({direction: 'from-right'})} timing={springTiming({config: {damping: 200}, durationInFrames: T})} />
      <TransitionSeries.Sequence durationInFrames={BODY}><Body /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={fade()} timing={linearTiming({durationInFrames: T})} />
      <TransitionSeries.Sequence durationInFrames={OUTRO}><Outro /></TransitionSeries.Sequence>
    </TransitionSeries>
    <Audio src={staticFile('music.wav')} volume={music} />
    <Sequence from={VO1}><Audio src={staticFile('vo1.wav')} volume={1} /></Sequence>
    <Sequence from={VO2}><Audio src={staticFile('vo2.wav')} volume={1} /></Sequence>
    {/* SFX land 2-3 frames before their visual hits */}
    <Sequence from={0} durationInFrames={20}><Audio src={staticFile('hit.mp3')} volume={0.5} /></Sequence>
    <Sequence from={INTRO - T - 3} durationInFrames={30}><Audio src={staticFile('whoosh.mp3')} volume={0.6} /></Sequence>
    <Sequence from={INTRO - T + 6} durationInFrames={8}><Audio src={staticFile('click.mp3')} volume={0.35} /></Sequence>
    <Sequence from={INTRO + BODY - 2 * T - 45} durationInFrames={45}><Audio src={staticFile('riser.mp3')} volume={(f) => interpolate(f, [0, 45], [0.05, 0.45], {extrapolateRight: 'clamp'})} /></Sequence>
    <Sequence from={INTRO + BODY - 2 * T - 2} durationInFrames={25}><Audio src={staticFile('whoosh.mp3')} volume={0.6} /></Sequence>
  </AbsoluteFill>;
};
