const fs = require('fs');
const path = require('path');
const {spawn} = require('child_process');
const {once} = require('events');
const sharp = require('sharp');
const root = __dirname;
const asset = name => fs.readFileSync(path.join(root,'assets',name+'.svg'),'utf8').trim().replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
const clamp = v => Math.max(0,Math.min(1,v));
const ease = (t,a,b) => { const x=clamp((t-a)/(b-a)); return x*x*(3-2*x); };
const shift = (x,y,scale,art,angle=0) => '<g transform="translate('+x+' '+y+') rotate('+angle+') scale('+scale+')">'+art+'</g>';
const rect = (x,y,w,h,c,r=0) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"/>';
const txt = (x,y,s,size,fill,font='Georgia',weight='bold',anchor='middle') => '<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" font-family="'+font+'" font-weight="'+weight+'" font-size="'+size+'" fill="'+fill+'">'+s+'</text>';

const id='EP006',seconds=17;
const kitchen=asset('kitchen'), visitor=asset('visitor'), pickle=asset('pickle');
const ink='#354c46',cream='#fff0c9',mint='#9ec4a9',red='#b35142';
function card(t){
 const hit=ease(t,8.9,9.03), wobble=Math.sin(18*t)*Math.max(0,1-Math.abs(t-9.03)*4)*1.8;
 let a=rect(0,0,358,208,ink,17)+rect(4,4,350,200,'#fce6b9',15)+rect(14,14,330,180,'#fcf0d0',10);
 a+=txt(179,55,'Fridge Regular',38,ink)+txt(179,85,'VISIT CARD',17,red,'Trebuchet MS');
 for(let i=0;i<5;i++){
   const x=56+i*61;
   a+='<circle cx="'+x+'" cy="127" r="21" fill="none" stroke="#b9936e" stroke-width="2" stroke-dasharray="4 4"/>';
   if(i<4||hit>.45)a+='<circle cx="'+x+'" cy="127" r="14" fill="#586957"/><path d="M'+(x-7)+' 127l4 4 9-11" fill="none" stroke="#eaeac1" stroke-width="3"/>';
 }
 a+=txt(179,177,t<9.1?'ONE PUNCH PER VISIT':'FIVE VISITS!',19,ink,'Trebuchet MS');
 // The lever strikes the last circle only.
 if(t<9.45)a+=shift(299,-22+134*ease(t,8.63,9)-144*ease(t,9.03,9.42),1,'<path d="M-16-30h32v39l-6 16h-20l-6-16z" fill="#e38169" stroke="#395246" stroke-width="4"/><path d="M-9 13H9v13H-9z" fill="#58736a"/>');
 return shift(71,520+230*(1-ease(t,6.6,7.3)),1,a,wobble);
}
function scene(t){
 const cycles=[[2.65,3.03,3.58],[5.28,5.65,6.14],[12.76,13.13,13.88]];
 let closed=1-ease(t,0,.55);
 for(const [a,b,c] of cycles)closed+=ease(t,a,b)-ease(t,c,c+.44);
 const final=t>=13.7;
 let s=kitchen;
 const nod=2.2*Math.sin(t*3.3)+8*ease(t,3.5,4.2)-9*ease(t,6.2,6.7);
 const vx=133+(t<5.6?7*Math.sin(t*2):0);
 const blink=Math.abs(Math.sin(t*2.2))>.995;
 s+=shift(vx,274+nod,1.13,visitor+ '<g fill="'+ink+'"><circle cx="'+(110+4*Math.sin(t*3))+'" cy="145" r="5"/><circle cx="'+(179+4*Math.sin(t*3))+'" cy="142" r="5"/></g>'+(blink?'<path d="M80 145h49m22-4h46" stroke="#ab7b60" stroke-width="8"/>':'')+(final?'<ellipse cx="138" cy="192" rx="11" ry="9" fill="#73524a"/>':''));
 // Inside lip, shelves and a molded vent make the reverse angle legible.
 s+='<path d="M0 0h540v960H0zM39 198v488h462V198z" fill="#94bbaa" fill-rule="evenodd"/><path d="M24 185h494v516H24z" fill="none" stroke="#496d62" stroke-width="8"/><path d="M32 199h475M31 686h481" stroke="#e2e7c7" stroke-width="13"/>';
 for(let i=0;i<11;i++)s+=rect(145+i*24,135,14,7,'#5d8478',3);
 s+='<path d="M0 678h540l-33 48H28z" fill="#d8dfbf" stroke="#527c70" stroke-width="4"/>'+rect(0,721,540,16,'#699384')+rect(0,738,540,222,'#abcbb1');
 const hop=5*Math.abs(Math.sin(t*3.3)), wave=final?Math.sin(t*9)*17:4*Math.sin(t*3);
 s+=shift(112,540-hop,1,pickle+shift(75,85,1,'<path d="M0 0q17 1 24-19m0 0-1-8m1 8 7-4" stroke="'+ink+'" fill="none" stroke-width="3.5" stroke-linecap="round"/>',wave));
 s+=rect(49,169,149,39,'#365b55',12)+txt(124,196,t<3.3?'11:58 PM':(t<5.9?'11:59 PM':'12:00 AM'),22,cream,'Consolas');
 if(t>=6.6&&t<10.25)s+=card(t);
 if(t>=10.25&&t<12.95){
   const y=520+24*(1-ease(t,10.25,10.47));
   s+=shift(71,y,1,rect(0,0,358,202,ink,15)+rect(5,5,348,192,'#fde9b8',12)+txt(179,55,'YOUR REWARD',21,red,'Trebuchet MS')+txt(179,112,'One more look.',36,ink)+txt(179,161,'REDEEM AT FRIDGE',17,red,'Consolas'));
 }
 // A short push-in after redemption lands on an independently waving clerk.
 const close=ease(t,13.9,15.0)*.34;
 if(close>0)s=shift(-close*228,-close*548,1+close,s);
 if(closed>0){
   const x=540*(1-closed);
   s+=shift(x,0,1,rect(0,0,545,960,'#659483')+rect(13,0,8,960,'#d8dcb9')+rect(49,330,20,170,'#36584e',9)+rect(52,325,14,167,'#ebd7aa',7)+shift(138,389,1,rect(0,0,215,147,'#ffdfa4',2)+txt(107,74,'GROCERIES',25,ink,'Trebuchet MS')+txt(107,110,'tomorrow',23,red,'Georgia','normal')+'<circle cx="106" cy="12" r="9" fill="#bf6955"/>',-5));
 }
 return s;
}
async function render() {
 const args=['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',path.join(root,'assets','score.wav'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',path.resolve(root,'../../../exports',id+'_final.mp4')];
 const ff=spawn(process.env.FFMPEG || 'ffmpeg',args,{stdio:['pipe','ignore','inherit']});
 const done=once(ff,'close');
 for(let i=0;i<seconds*24;i++) {
   const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 540 960">'+scene(i/24)+'</svg>';
   const pixels=await sharp(Buffer.from(svg)).flatten({background:'#172638'}).removeAlpha().raw().toBuffer();
   if(!ff.stdin.write(pixels)) await once(ff.stdin,'drain');
 }
 ff.stdin.end(); const [code]=await done; if(code)throw Error('Encoder exit '+code);
}
render().catch(e=>{console.error(e);process.exitCode=1;});
