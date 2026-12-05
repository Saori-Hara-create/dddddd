import React from 'react';
import {AbsoluteFill, Audio, Composition, Easing, Img, interpolate, registerRoot, staticFile, useCurrentFrame} from 'remotion';

const ink = '#172d32';
const cream = '#fff4df';
const box = (left, top, width, height) => ({position:'absolute', left, top, width, height});
const image = (path, left, top, width, height) =>
  <Img src={staticFile(path)} style={box(left, top, width, height)}/>;

function Bubble({left, top, text, dark = false}) {
  return <div style={{...box(left,top,'auto','auto'), padding:'12px 24px', borderRadius:24,
    background:dark ? ink : '#cee2df', color:dark ? cream : ink, font:'bold 46px Arial'}}>{text}</div>;
}

function TypingDots() {
  const frame = useCurrentFrame();
  const ease = (end) => interpolate(frame,[0,end],[0,1],{
    easing:Easing.inOut(Easing.quad),extrapolateRight:'clamp'});
  const travel = ease(132);
  const reaction = frame >= 144;
  const caption = frame < 120 ? 'Don’t touch that sentence.' : frame >= 216 ? 'I meant friendly fine.' : '';
  return <AbsoluteFill style={{background:ink,overflow:'hidden'}}>
    <AbsoluteFill style={{transform:'scale('+(1+0.045*ease(150))+')'}}>
      {image('backgrounds/apartment_day.png',0,0,1080,1920)}
      {image('props/phone.png',100,160,880,889)}
      <Bubble left={235} top={560} dark text={travel < 1 ? 'Fine' : 'Fine.'}/>
      {frame >= 192 && <Bubble left={182} top={705} text="That period hurt."/>}
      {image('characters/Kit_'+(reaction?'shock':'reach')+'.png',182,1030,430,532)}
      {image('characters/Hem_squint.png',675,1180,270,334)}
      {travel < 1 && <div style={{...box(745-401*travel,1150-538*travel-300*Math.sin(Math.PI*travel),16,16),background:'#ff956e',border:'3px solid '+ink,borderRadius:'50%'}}/>}
    </AbsoluteFill>
    {caption && <div style={{position:'absolute',top:1570,alignSelf:'center',padding:'16px 28px',borderRadius:24,background:ink,color:cream,font:'bold 56px Arial'}}>{caption}</div>}
    <Audio src={staticFile('audio/EP001_mix.wav')} trimBefore={192}/>
  </AbsoluteFill>;
}
registerRoot(()=> <Composition id="TypingDots" component={TypingDots} fps={24} durationInFrames={288} width={1080} height={1920}/>);
