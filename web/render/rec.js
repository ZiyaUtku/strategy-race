const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
await pg.goto('file://'+__dirname+'/strategy_race.html#video');await pg.waitForTimeout(400);
fs.mkdirSync(__dirname+'/frames',{recursive:true});
const ts=[];for(let i=0;i<30;i++)ts.push(0);for(let x=0;x<321;x+=0.28)ts.push(x);for(let i=0;i<150;i++)ts.push(321);
for(let k=0;k<ts.length;k++){await pg.evaluate(x=>window.setFrame(x),ts[k]);await pg.screenshot({path:`${__dirname}/frames/f${String(k).padStart(5,'0')}.jpg`,type:'jpeg',quality:95});}
console.log(ts.length);await b.close();})();
