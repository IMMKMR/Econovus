import puppeteer from 'puppeteer-core';
import fs from 'fs';
const ROOT = 'F:/COVANA/Econovus/website-v2/';
const pages = ['index.html','home-v2.html','about.html','solutions.html','solution.html?id=battery','solution.html?id=onsite','sustainability.html','technology.html','insights.html','contact.html','legal.html'];
const b = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', userDataDir: 'C:/Users/emmas/AppData/Local/Temp/claude/s/567108569347/scratchpad/chromeprof12' });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900 });
const errs = []; let cur = '';
p.on('pageerror', e => errs.push(`${cur} JS-ERROR ${e.message}`));
p.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) errs.push(`${cur} CONSOLE ${m.text()}`); });
p.on('response', r => { const u = r.url(); if (r.status() >= 400 && !/favicon/.test(u)) errs.push(`${cur} HTTP ${r.status()} ${u.replace('http://localhost:5175','')}`); });
const links = new Set();
for (const pg of pages) {
  cur = pg;
  await p.goto('http://localhost:5175/' + pg, { waitUntil: 'networkidle2', timeout: 60000 }).catch(e => errs.push(pg + ' GOTO ' + e.message));
  await new Promise(r => setTimeout(r, 1000));
  await p.evaluate(() => document.getElementById('intro-skip-btn')?.click());
  await new Promise(r => setTimeout(r, 1500));
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < H; y += 700) { await p.evaluate(y => scrollTo(0, y), y); await new Promise(r => setTimeout(r, 160)); }
  await new Promise(r => setTimeout(r, 1200));
  (await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')))).forEach(h => links.add(pg.split('?')[0] + ' -> ' + h));
  const blank = await p.evaluate(() => [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map(i => i.getAttribute('src')));
  blank.forEach(s => errs.push(`${pg} BROKEN-IMG ${s}`));
}
await b.close();
// internal links: file must exist, anchors must exist on target page
const bad = [];
for (const l of links) {
  const [from, h] = l.split(' -> ');
  if (/^(https?:|mailto:|tel:|#$)/.test(h) || h === '#') continue;
  const [file, hash] = h.replace('./', '').split('#');
  const f = (file || from).split('?')[0];
  if (!fs.existsSync(ROOT + f)) { bad.push(`${from}: missing page ${h}`); continue; }
  if (hash) { const html = fs.readFileSync(ROOT + f, 'utf8'); if (!html.includes(`id="${hash}"`) && !/careers/.test(hash)) bad.push(`${from}: missing anchor ${h}`); }
}
console.log('ERRORS:', errs.length); errs.forEach(e => console.log('  ' + e));
console.log('BAD LINKS:', bad.length); [...new Set(bad)].forEach(e => console.log('  ' + e));
