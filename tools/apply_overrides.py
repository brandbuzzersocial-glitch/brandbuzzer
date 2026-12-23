import json,re,glob,os
OUT=os.environ.get('BB_OUT','/home/claude/site/dist');OVR=os.environ.get('BB_OVR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'overrides'))
for f in glob.glob(OVR+'/*.json'):
  s=os.path.basename(f)[:-5];o=json.load(open(f));p=f'{OUT}/blog/{s}/index.html'
  if not os.path.exists(p): continue
  t=open(p).read()
  old=re.search(r'<title>(.*?)</title>',t).group(1)
  if old!=o['title']: t=t.replace(old,o['title'])
  if o['faq'] and 'id="faq-ld"' not in t:
    m=re.search(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',t,re.S)
    t=t[:m.start()]+o['faq']+t[m.end():] if m else t.replace('</head>',o['faq']+'\n</head>',1)
  for a,b in o.get('rep',[]): t=t.replace(a,b)
  if o.get('altfix'): t=re.sub(r'(<div class="ahero"><img[^>]*alt=")[^"]*"',lambda m:m.group(1)+o['altfix']+'"',t,count=1)
  open(p,'w').write(t);print('override',s)
# drop the generic site FAQPage on pages that carry their own FAQPage
for p in glob.glob(OUT+'/**/*.html',recursive=True):
  t=open(p).read()
  if len(re.findall(r'<script type="application/ld\+json"[^>]*>[^<]*FAQPage',t))>1:
    m=re.search(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": \[\{"@type": "Question", "name": "What does Brand Buzzer do\?".*?</script>\n?',t,re.S)
    if m: t=t[:m.start()]+t[m.end():];open(p,'w').write(t);print('dedupe faq',p.replace(OUT+'/',''))
