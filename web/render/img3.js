const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1350},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/panel_wide_built.html');await p.waitForTimeout(300);await p.screenshot({path:__dirname+'/strategies_2000_2026_wide.png'});await b.close();})();
