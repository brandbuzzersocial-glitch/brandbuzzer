const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=process.env.BB_OUT||require('path').join(__dirname,'dist');const SITE='https://www.brandbuzzersocial.com';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(''+(process.env.BB_URL||'http://localhost:8765/')+'index.html');await p.waitForTimeout(1500);
const routes=await p.evaluate(()=>{const{PAGES,SV,RES,BLOG,IDS}=__bb;return ['home',...Object.keys(PAGES),...SV.map(s=>'service-'+s.id),...RES.map(r=>'resource-'+r.id),...BLOG.map(r=>'blog-'+r.id),...IDS.map(i=>'case-'+i)]});
const urls=[];
for(const h of routes){
  await p.goto('about:blank');await p.goto(''+(process.env.BB_URL||'http://localhost:8765/')+'index.html#'+h,{waitUntil:'load'});await p.waitForTimeout(h==='home'?2500:1200);
  const res=await p.evaluate(h=>{const{isRoute,H2P}=__bb;
    document.documentElement.dataset.static='1';
    const onHome=!document.getElementById('home-v').hidden;
    document.querySelectorAll('a[href^="#"]').forEach(a=>{const x=a.getAttribute('href').slice(1);if(!x)return;if(x==='home'||isRoute(x))a.setAttribute('href',H2P(x));else if(!onHome)a.setAttribute('href','/#'+x)});
    document.querySelectorAll('dialog[open]').forEach(d=>d.close());
    const base=document.createElement('base');base.href='/';document.head.prepend(base);
    if(!onHome){document.getElementById('home-v').remove();const s=document.createElement('script');s.textContent='window.__NOHV=1';document.head.prepend(s);document.querySelectorAll('script[type="module"]').forEach(x=>{if(/bb3d/.test(x.textContent))x.remove()});document.querySelectorAll('script[type="importmap"]').forEach(x=>x.remove());
      document.querySelectorAll('script[type="application/ld+json"]').forEach(x=>{if(!x.classList.contains('ldp')&&/"FAQPage"/.test(x.textContent)&&/What does Brand Buzzer do\?/.test(x.textContent))x.remove()})}
    const cv=document.getElementById('bb3d');if(cv){cv.removeAttribute('width');cv.removeAttribute('height');cv.removeAttribute('style')}
    document.querySelectorAll('#toast').forEach(x=>x.remove());
    const img=document.querySelector('meta[property="og:image"]').content;
    return {html:'<!DOCTYPE html>\n'+document.documentElement.outerHTML.replace('<script type="text/x-restore">','<script>'),path:H2P(h),img,title:document.title,h1s:document.querySelectorAll('h1').length};
  },h);
  const dir=path.join(OUT,res.path);fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'index.html'),res.html);
  urls.push({h,loc:SITE+res.path,img:res.img,title:res.title,h1s:res.h1s});
}
fs.writeFileSync(path.join(OUT,'routes.json'),JSON.stringify(urls,null,1));
const blog=await p.evaluate(()=>{const{BLOG,RES,BLOGI}=__bb;return [...BLOG,...RES].map(r=>({id:r.id,t:r.t,ex:r.ex,cat:r.cat,im:r.im,k:BLOGI[r.id]?'blog':'resources'}))});
fs.writeFileSync(path.join(OUT,'posts.json'),JSON.stringify(blog));
console.log(urls.length,errs);await b.close()})();
