// SVG入りのHTMLをPNGにする。使い方：node render.mjs <html> <png> <倍率> [<html> <png> <倍率> …]
// 必要なもの：npm の @sparticuz/chromium と playwright-core（ZUMEN_NODE か ~/zumen-tools/node に置く。README.md を見る。リポジトリには入れない）
import {createRequire} from 'module'; import os from 'os'; import path from 'path';
const req=createRequire(path.join(process.env.ZUMEN_NODE||path.join(os.homedir(),'zumen-tools','node'),'x.js'));
const c=(await import(req.resolve('@sparticuz/chromium'))).default; const {chromium}=(await import(req.resolve('playwright-core'))).default;
const a=process.argv.slice(2),jobs=[]; for(let i=0;i<a.length;i+=3) jobs.push(a.slice(i,i+3));
const b=await chromium.launch({executablePath:await c.executablePath(),args:c.args});
await Promise.all(jobs.map(async([h,o,k])=>{const p=await b.newPage({viewport:{width:1300,height:900},deviceScaleFactor:+k});await p.goto('file://'+path.resolve(h));await p.evaluate(()=>document.fonts.ready);await p.locator('svg').first().screenshot({path:o});}));
await b.close();
