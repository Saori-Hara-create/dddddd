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

const id='EP005',seconds=18;
let gate;
const count=asset('count'), parcel=asset('parcel');
const chalk='<g fill="none" stroke="#302537" stroke-width="4.5" stroke-linecap="round"><path d="m42 58 8 3m26 1 8-3M41 69q21 14 44 1l-6 13-6-9m-23-1 5 11 4-10"/></g>';
function stamp(text,color) {
 return '<rect x="81" y="653" width="350" height="70" rx="4" fill="#f3e1be" stroke="'+color+'" stroke-width="4"/>'+txt(256,699,text,32,color,'Bahnschrift');
}
function scene(t) {
 const first=t<3.45, photo1=t>=3.45&&t<6.5, drawing=t>=6.5&&t<11, photo2=t>=11&&t<15;
 const camera=photo1||photo2;
 const breath=2*Math.sin(t*3.8);
 const z=drawing?1.28:(!camera&&t>=15?1.13:1.01+.025*ease(t,0,3.4));
 let art=gate;
 // Rain runs behind the parcel, in front of the masonry.
 for(let i=0;i<28;i++){
  const x=(i*131+13)%545,y=160+((i*83+t*(85+i%4*15))%505);
  art+='<path d="M'+x+' '+y+'l-4 12" stroke="#a9c7ce" opacity=".24" stroke-width="1.4"/>';
 }
 const lean=drawing?-6*ease(t,6.5,7.4):0, bob=camera?0:breath;
 let face=count;
 if(t>=15.32){
   face=face.replace(/<path d="M84 109[^>]+\/><path d="M93 113[^>]+\/>/, '<path d="M91 114q24-13 49-5" fill="none" stroke="#493948" stroke-width="4"/><path d="m94 113 6 9 4-12m24-2 3 9 5-8" fill="#f9efd4" stroke="#443745" stroke-width="1.5"/>');
   face=face.replace('cx="95" cy="81"','cx="97" cy="85"').replace('cx="150" cy="75"','cx="152" cy="78"');
 }
 if(!camera)art+=shift(114,333+bob,1.15,face,lean);
 const bx=196,by=542+bob;
 const lineReveal=drawing?ease(t,7.3,9.6):(t>=11?1:0);
 art+=shift(bx,by,1,parcel+'<svg x="0" y="0" width="'+(lineReveal*95+.001)+'" height="116" overflow="hidden">'+chalk+'</svg>');
 if(drawing && t<10.15){
   const x=bx+32+62*lineReveal,y=by+47+24*lineReveal;
   art+=shift(x,y,1,'<path d="M0 0l5-16 56-49 8 9L13-5z" fill="#f8d086" stroke="#392e38" stroke-width="3"/><path d="M0 0l3-8 5 5z" fill="#251d2d"/><path d="M40-47q-6-19 5-19l8 6q8-16 16-10l15 22-20 19-18-5z" fill="#b9c9bc" stroke="#292a40" stroke-width="3"/>');
 }
 art=shift(270-z*259,500-z*508,z,art);
 if(camera) {
   art+= '<path d="M0 0h540v236H0zM0 714h540v246H0z" fill="#202b39"/>'+rect(34,235,472,5,'#94ada8')+rect(34,713,472,5,'#94ada8');
   const center=photo1?245:264,y=photo1?453:599;
   const color=photo1?'#ffaf9c':'#b8e4ad';
   art+=shift(center,y,1,'<path d="M-48-26v-18h19m58 0h19v18m0 52v18H29m-58 0h-19V26" fill="none" stroke="'+color+'" stroke-width="4"/>');
   art+=txt(256,191,'DELIVERY CAMERA',22,'#c9d7cc','Consolas');
   art+=stamp(photo1?'NO FACE FOUND':(t<11.65?'CHECKING…':'PROOF OF LIFE: OK'),photo1?'#9b413f':'#316650');
 } else {
   if(t<15)art+=rect(59,151,395,65,'#252537',8)+txt(256,193, first?'Proof of life, please.':(drawing?'One moment.':'Accepted.'),32,'#fae8c8');
   if(t>=15){
     // The box alone is celebrated. The count looks on over its receipt.
     const lift=ease(t,15.1,15.8);
     art+=shift(95,900-lift*185,1,'<path d="M0 0h322v75l-8-5-8 5-8-5-8 5-8-5-8 5H0z" fill="#f2dfb9" stroke="#423144" stroke-width="3"/>'+txt(161,27,'DELIVERY RECEIPT',16,'#665049','Consolas')+txt(161,56,'Living recipients: 1',25,'#31283a','Consolas'));
   }
 }
 // The shutter is a single short iris close, never a repeated flash.
 for(const cut of [3.45,11]){ const k=Math.max(0,1-Math.abs(t-cut)/.14);if(k>0)art+=rect(0,0,540,480*k,'#202032')+rect(0,960-480*k,540,480*k,'#202032'); }
 return art;
}
async function render() {
 // The masonry is painted once; only the rain, actors and camera move.
 const plate=await sharp(path.join(root,'assets','gate.svg'),{density:216}).png().toBuffer();
 gate='<image x="0" y="0" width="540" height="960" href="data:image/png;base64,'+plate.toString('base64')+'"/>';
 const args=['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',path.join(root,'assets','score.wav'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',path.resolve(root,'../../../exports',process.env.EP005_OUTPUT || id+'_final.mp4')];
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
