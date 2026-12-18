Brand Buzzer website - deploy notes

1. Upload everything in this folder to the ROOT of https://www.brandbuzzersocial.com
   (any static host: Netlify, Vercel, Cloudflare Pages, cPanel, S3...).
2. Every page is a real pre-built URL, e.g. /services/seo/, /blog/roas-is-not-the-goal/.
   The host must serve folder/index.html for /folder/ (all static hosts do this by default).
3. Use 404.html as the custom 404 page.
4. Submit https://www.brandbuzzersocial.com/sitemap.xml in Google Search Console and Bing Webmaster Tools.
5. Lead forms: set LEAD_ENDPOINT in each page's script (search for LEAD_ENDPOINT) to your form backend.
6. Includes robots.txt, sitemap.xml (with images), blog/feed.xml (RSS) and llms.txt (for AI search engines).
