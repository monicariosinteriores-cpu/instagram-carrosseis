const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{
 const mode=process.argv[2];const b=await chromium.launch();
 const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+__dirname+'/'+(process.env.DIR?'../'+process.env.DIR:'.')+'/index.html');await pg.waitForFunction('window.ready');
 if(mode==='stills'){const ts=process.argv.slice(3).map(Number);
   for(const t of ts){await pg.evaluate(t=>render(t),t);await pg.screenshot({path:`stills/t${t}.jpg`,type:'jpeg',quality:70});}
 } else {
   const END=await pg.evaluate('END'),fps=30,out=process.argv[3];
   const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
   for(let f=0;f<Math.round(END*fps);f++){await pg.evaluate(t=>render(t),f/fps);const buf=await pg.screenshot({type:'jpeg',quality:92});
     if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
   ff.stdin.end();await new Promise(r=>ff.on('close',r));
 }
 await b.close();})();
