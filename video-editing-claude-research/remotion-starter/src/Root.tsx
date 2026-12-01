import React from "react";
import { Composition } from "remotion";
import { Edit, EditPlan, defaultPlan } from "./Edit";

// One composition. Everything about a specific video lives in the edit plan (props JSON),
// so Claude edits data, not code, for each new video.
export const RemotionRoot: React.FC = () => (
  <Composition
    id="Edit"
    component={Edit}
    width={1080}
    height={1920}
    fps={60}
    durationInFrames={300}
    defaultProps={defaultPlan}
    calculateMetadata={({ props }) => {
      const p = props as EditPlan;
      return {
        fps: p.fps ?? 60,
        durationInFrames: Math.max(1, Math.round((p.durationSec ?? 5) * (p.fps ?? 60))),
      };
    }}
  />
);
