const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:2000},deviceScaleFactor:1.5});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/panel_built.html');await p.waitForTimeout(300);await p.screenshot({path:__dirname+'/strategies_2000_2026_linkedin.png'});await b.close();})();
