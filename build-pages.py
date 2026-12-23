#!/usr/bin/env python3
"""Build a static edition from the public Markdown files in this worktree."""
import html, json, posixpath, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit,unquote
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent
REPO='https://github.com/StinkWind/BRAIN.RAID'
docs=[
 ('README.md','Introduction'),('AGENTS.md','Agent entry point'),('METHODOLOGY.md','The six stages'),('CORRESPONDENCE.md','Correspondence'),('ORCHESTRATION.md','Orchestration'),('TEMPLATES.md','Working templates'),('EXAMPLES.md','Worked examples'),('VALIDATION.md','Validation & limits'),('correspondence/README.md','Correspondence toolkit'),('correspondence/AGENTS.md','Standalone entry point'),('correspondence/NOTIFICATIONS.md','Notifications'),('correspondence/ASSESSMENT-NOTIFICATIONS.md','Assessment notifications'),('correspondence/C03-EVIDENCE-SUMMARY.md','Evidence summary')]
paths={p:p[:-3]+'.html' for p,_ in docs}
stages=[('ASSESS','Identify a meaningful gap and agree a proportionate campaign.'),('ACQUIRE','Gather targeted evidence, stop when it is sufficient.'),('DISTIL','Decide whether to build, create, upgrade, reference or reject.'),('EQUIP','Prepare the smallest justified improvement.'),('PROVE','Test actual behaviour, usefulness and safety.'),('DEPLOY','Integrate verified changes with a reversible handover.')]
esc=html.escape
def slug(s):return re.sub(r'[^\w-]','',re.sub(r'\s+','-',s.strip().lower()))
def rel(src,dst):return posixpath.relpath(dst,posixpath.dirname(src) or '.')
def shell(title,body,src='index.html'):
 home=rel(src,'index.html'); css=rel(src,'pages.css')
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="BRAIN.RAID — operator-directed methodology for building a more useful AI environment."><title>{esc(title)} | BRAIN.RAID</title><link rel="stylesheet" href="{css}"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="masthead"><a class="brand" href="{home}">STINKWIND UNIVERSITY PRESS</a><nav aria-label="Primary"><a href="{home}#method">Methodology</a><a href="{rel(src,'CORRESPONDENCE.html')}">Correspondence</a><a href="{home}#library">Manual</a><a href="{REPO}">GitHub ↗</a></nav></div></header>{body}<footer><div class="wrap"><span>BRAIN.RAID · Experimental Edition v0.3.0 · MMXXVI</span><span><a href="{REPO}/blob/main/LICENSE">MIT documentation & code</a> · Artwork rights reserved</span></div></footer></body></html>'''
def safe_link(link,src,dst):
 u=urlsplit(link)
 if u.scheme or u.netloc or not u.path: return link
 resolved=posixpath.normpath(posixpath.join(posixpath.dirname(src),unquote(u.path)))
 if resolved in paths:return urlunsplit(('', '',rel(dst,paths[resolved]),u.query,u.fragment))
 if resolved=='correspondence' or resolved=='correspondence/':return rel(dst,'correspondence/README.html')
 return urlunsplit(('', '',rel(dst,resolved),u.query,u.fragment))
index=[]
for src,label in docs:
 dst=paths[src]
 raw=(ROOT/src).read_text()
 result=subprocess.run(['gh','api','markdown','--input','-'],input=json.dumps({'text':raw,'mode':'gfm'}),text=True,check=True,capture_output=True)
 soup=BeautifulSoup(result.stdout,'html.parser')
 for a in soup.find_all('a',href=True):a['href']=safe_link(a['href'],src,dst)
 for im in soup.find_all('img',src=True):im['src']=safe_link(im['src'],src,dst);im['loading']='lazy'
 for t in soup.find_all('table'):
  wrapper=soup.new_tag('div',attrs={'class':'table-scroll'});t.wrap(wrapper)
 used=set(); heads=[]
 for tag in soup.find_all(['h1','h2','h3','h4']):
  base=slug(tag.get_text(' ',strip=True)); k=base;n=1
  while k in used:k=base+'-'+str(n);n+=1
  used.add(k);tag['id']=k
  if tag.name in ('h2','h3'):heads.append((k,tag.get_text(' ',strip=True)))
 # Search index is segmented by heading.
 current={'title':label,'url':dst,'text':''}
 for node in soup.contents:
  if not getattr(node,'name',None):continue
  if node.name in ('h2','h3'):
   if current['text'].strip():index.append(current)
   current={'title':label+' · '+node.get_text(' ',strip=True),'url':dst+'#'+node['id'],'text':''}
  else:current['text']+=' '+node.get_text(' ',strip=True)
 if current['text'].strip():index.append(current)
 menu=''.join(f'<a href="{rel(dst,paths[p])}"'+(' aria-current="page"' if p==src else '')+f'>{esc(l)}</a>' for p,l in docs)
 first=soup.find('h1')
 h1=str(first.extract()) if first else f'<h1>{esc(label)}</h1>'
 toc=('<nav class="toc" aria-label="Contents"><strong>On this page</strong><ul>'+''.join(f'<li><a href="#{esc(k)}">{esc(t)}</a></li>' for k,t in heads)+'</ul></nav>') if heads else ''
 body=f'<main id="main" class="wrap reader"><aside class="side"><details class="manual-nav" open><summary class="kicker">Manual contents</summary>{menu}</details></aside><script>if(matchMedia("(max-width:760px)").matches)document.querySelector(".manual-nav").open=false;</script><article class="article"><div class="kicker">BRAIN.RAID / {esc(label)}</div>{h1}<p><a href="{REPO}/blob/main/{src}">Original Markdown ↗</a></p>{toc}{soup}</article></main>'
 (ROOT/dst).write_text(shell(label,body,dst))
cards=''.join(f'<a class="stage" href="METHODOLOGY.html#{i+1}-{name.lower()}"><span class="num">0{i+1}</span><h3>{name}</h3><p>{esc(desc)}</p></a>' for i,(name,desc) in enumerate(stages))
links=''.join(f'<a href="{paths[p]}"><strong>{esc(l)}</strong><span>Read →</span></a>' for p,l in docs)
body=f'''<main id="main" class="wrap"><section class="hero"><div><div class="kicker">Department of Applied Intelligence · Experimental Edition</div><h1>BRAIN.<br>RAID</h1><h2>Acquire intelligence.<br>Distil knowledge.<br>Equip agents.</h2><p>An experimental, operator-directed methodology for turning a general-purpose AI environment into a more useful, specialised working environment.</p><div class="actions"><a class="btn" href="README.html">Read the introduction</a><a class="btn alt" href="BRAIN.RAID-Manual.pdf">Download the manual ↓</a></div></div><img src="assets/cover.jpg" alt="BRAIN.RAID experimental edition cover, Professor Sniffy and the six stages"></section><section class="section" id="method"><div class="section-head"><h2>The six stages</h2><a href="METHODOLOGY.html">Read the methodology →</a></div><div class="stages">{cards}</div><p>Decision points, not compulsory paperwork. Stop, revise or reject when the evidence warrants it.</p></section><section class="section feature"><img src="assets/correspondence-cover.jpg" alt="Correspondence experimental edition cover" loading="lazy"><div><div class="kicker">Optional supervision protocol</div><h2>Correspondence</h2><p>Observe delegated work, intervene within agreed authority, assess the evidence and retire supervision. Use independently or with BRAIN.RAID.</p><a class="btn" href="CORRESPONDENCE.html">Explore Correspondence</a></div></section><section class="section" id="library"><h2>Read the manual</h2><form id="manual-search" class="search" role="search"><label for="query" class="skip">Search the manual</label><input id="query" type="search" placeholder="Search the manual…" autocomplete="off"><button class="btn" type="submit">Search</button></form><div class="results" id="results" aria-live="polite"></div><div class="library">{links}</div></section><section class="section"><h2>Begin a campaign</h2><p>Give your AI access to the public repository and ask it to read the agent entry point. No paid account, additional agent or terminal is required to begin.</p><blockquote>Read this repository and initiate BRAIN.RAID for my environment.</blockquote><div class="actions"><a class="btn" href="AGENTS.html">Agent entry point</a><a class="btn alt" href="{REPO}">View repository ↗</a></div></section></main><script src="search.js" defer></script>'''
(ROOT/'index.html').write_text(shell('A methodology for applied intelligence',body))
(ROOT/'search-index.json').write_text(json.dumps(index,ensure_ascii=False))
(ROOT/'.nojekyll').touch()
print(f'Built {len(docs)+1} pages and {len(index)} searchable sections.')
