import {Easing} from 'remotion';
import {FONT_FAMILY} from './fonts';
export const theme = {
  color: {base: '#0A0A0F', hero: '#7C3AED', accent: '#22D3EE', text: '#F4F4F5', dim: '#A1A1AA'},
  font: {display: `${FONT_FAMILY}, sans-serif`},
  ease: {out: Easing.out(Easing.cubic), inOut: Easing.inOut(Easing.cubic), in: Easing.in(Easing.cubic)},
  spring: {smooth: {damping: 200}, bouncy: {damping: 12, stiffness: 120}},
  clamp: {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const,
};
