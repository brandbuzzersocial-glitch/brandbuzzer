import json,re,html,os
import os
D=os.environ.get('BB_OUT','dist');S='https://www.brandbuzzersocial.com'
R=json.load(open(f'{D}/routes.json'));P=json.load(open(f'{D}/posts.json'))
pri=lambda l:'1.0' if l==S+'/' else ('0.9' if l.count('/')==4 else '0.7')
x=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
LASTMOD={S+'/blog/meta-ad-fatigue/':'2027-01-02',S+'/digital-marketing-agency-jaipur/':'2027-01-02',S+'/services/meta-ads/':'2027-01-02',S+'/services/seo/':'2027-01-02',S+'/blog/microsoft-ads-vs-google-ads/':'2027-01-01',S+'/services/consultation/':'2027-01-01',S+'/services/microsoft-ads/':'2027-01-01',S+'/blog/ad-creative-testing/':'2026-12-31',S+'/services/video/':'2026-12-31',S+'/services/pr/':'2026-12-31',S+'/blog/performance-marketing-vs-digital-marketing/':'2026-12-30',S+'/services/branding/':'2026-12-30',S+'/services/social/':'2026-12-30',S+'/blog/':'2027-01-02',S+'/':'2027-01-02',S+'/services/':'2027-01-02',S+'/blog/service-page-seo/':'2026-12-29',S+'/services/web/':'2026-12-29',S+'/blog/white-label-ppc-reporting/':'2026-12-28',S+'/services/media-buying/':'2026-12-28',S+'/services/global-marketing/':'2026-12-28',S+'/blog/google-ads-negative-keywords/':'2026-12-27',S+'/services/google-ads/':'2026-12-27',S+'/blog/meta-conversions-api/':'2026-12-26',S+'/blog/performance-marketing-kpis/':'2026-12-24',S+'/blog/tiktok-spark-ads/':'2026-12-25',S+'/services/tiktok-ads/':'2026-12-25',S+'/services/performance/':'2026-12-26',S+'/services/white-label-ads/':'2026-12-26'}
for r in R:
    x.append(f'<url><loc>{r["loc"]}</loc><lastmod>{LASTMOD.get(r["loc"],"2026-12-18")}</lastmod><changefreq>{"weekly" if "/blog" in r["loc"] or r["loc"]==S+"/" else "monthly"}</changefreq><priority>{pri(r["loc"])}</priority><image:image><image:loc>{r["img"]}</image:loc></image:image></url>')
x.append('</urlset>');open(f'{D}/sitemap.xml','w').write('\n'.join(x))
open(f'{D}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {S}/sitemap.xml\n')
it=''.join(f'<item><title>{html.escape(p["t"])}</title><link>{S}/{p["k"]}/{p["id"]}/</link><guid>{S}/{p["k"]}/{p["id"]}/</guid><category>{html.escape(p["cat"])}</category><description>{html.escape(p["ex"])}</description><pubDate>Tue, 01 Dec 2026 09:00:00 +0530</pubDate></item>' for p in P)
os.makedirs(f'{D}/blog',exist_ok=True)
open(f'{D}/blog/feed.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Brand Buzzer Blog</title><link>{S}/blog/</link><description>Performance marketing, SEO and AI search, branding, content and web, from the Brand Buzzer team.</description><language>en-in</language>{it}</channel></rss>')
lt=['# Brand Buzzer','','> Full-funnel digital marketing agency serving brands in India, the USA and worldwide: marketing strategy, branding and packaging design, website design and development, SEO and AI search optimization (AEO/GEO), Meta and Google ads, digital PR, social media marketing and video production. WhatsApp: +91 78785 84866.','','## Pages']
for r in R:lt.append(f'- [{r["title"]}]({r["loc"]})')
open(f'{D}/llms.txt','w').write('\n'.join(lt)+'\n')
h=open(f'{D}/index.html').read().replace('<meta name="robots" content="index,follow,max-image-preview:large">','<meta name="robots" content="noindex,follow">')
open(f'{D}/404.html','w').write(h)
for f in ('routes.json','posts.json'):os.remove(f'{D}/{f}')
# audit
miss=0
for r in R:
    p=D+r['loc'].replace(S,'')+'index.html';t=open(p).read();t=re.sub(r'<template id="hv-t">.*?</template>','',t,flags=re.S)
    m=re.findall(r'<img(?![^>]*\balt=)[^>]*>',t);miss+=len(m)
    d=re.search(r'<meta name="description" content="([^"]*)"',t).group(1)
    if not(70<=len(d)<=170):print('desc',len(d),r['loc'])
print('imgs without alt:',miss,'urls',len(R))
