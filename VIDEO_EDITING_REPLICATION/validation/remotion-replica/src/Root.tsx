import React from 'react';
import {Composition} from 'remotion';
import {Video, TOTAL} from './Video';
import {Intro} from './scenes/Intro';
import {Outro} from './scenes/Outro';
export const Root: React.FC = () => <>
  <Composition id="Replica" component={Video} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />
  <Composition id="IntroOnly" component={Intro} durationInFrames={90} fps={30} width={1920} height={1080} />
  <Composition id="OutroOnly" component={Outro} durationInFrames={90} fps={30} width={1920} height={1080} />
</>;
