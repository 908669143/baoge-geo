from pathlib import Path
from html.parser import HTMLParser
import json,re
root=Path(r"F:\AI_gongchang_moved\_baoge_github_pages_20261202\docs")
files=sorted(p for p in root.glob("*.html") if p.name != "404.html"); errors=[]; canon={}
class P(HTMLParser):
  def __init__(self): super().__init__(); self.links=[]; self.title=False; self.desc=False; self.can=False; self.lang=False
  def handle_starttag(self,tag,attrs):
    a=dict(attrs)
    if tag=="html": self.lang=bool(a.get("lang"))
    if tag=="title": self.title=True
    if tag=="meta" and a.get("name")=="description" and a.get("content"): self.desc=True
    if tag=="link" and a.get("rel")=="canonical" and a.get("href"): self.can=True; canon[str(f)]=a["href"]
    if tag=="a" and a.get("href"): self.links.append(a["href"])
for f in files:
  text=f.read_text(encoding="utf-8"); p=P(); p.feed(text)
  if not p.lang: errors.append(f"{f.name}: missing lang")
  if not p.title: errors.append(f"{f.name}: missing title")
  if not p.desc: errors.append(f"{f.name}: missing description")
  if not p.can: errors.append(f"{f.name}: missing canonical")
  for href in p.links:
    if href.startswith(("http://","https://","tel:","mailto:","#")): continue
    target=(f.parent/href.split("#",1)[0]).resolve()
    if href.split("#",1)[0] and not target.exists(): errors.append(f"{f.name}: broken {href}")
  for tok in ("零甲醛","第一品牌","行业第一","100%"):
    banned_identity=("抖音获客操盘手","AI 获客操盘手","AI获客操盘手","帮建材老板把线上获客跑通")
    for tok2 in banned_identity:
      if tok2 in text: errors.append(f"{f.name}: forbidden identity {tok2}")
    if tok in text: errors.append(f"{f.name}: banned {tok}")
  for m in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>',text,re.S):
    try: json.loads(m.group(1))
    except Exception as e: errors.append(f"{f.name}: bad jsonld {e}")
if len(canon)!=len(set(canon.values())): errors.append("duplicate canonicals")
print(json.dumps({"html_files":len(files),"canonical_count":len(canon),"errors":errors},ensure_ascii=False,indent=2))
raise SystemExit(1 if errors else 0)



