"""Refresh public lesson-title metadata only; no personal data or credentials."""
import json, re, time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
FEED=ROOT/'curriculum.json'
ORIGIN='https://www.churchofjesuschrist.org'
class Metadata(HTMLParser):
    def __init__(self):
        super().__init__(); self.titles=[]; self.capture=None; self.parts=[]; self.canonical=None; self.links=[]; self.href=None; self.anchor=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='meta' and a.get('property')=='og:title': self.titles.append(a.get('content',''))
        if tag=='link' and a.get('rel')=='canonical': self.canonical=a.get('href')
        if tag in ('title','h1') and self.capture is None: self.capture=tag; self.parts=[]
        if tag=='a': self.href=a.get('href'); self.anchor=[]
    def handle_data(self,data):
        if self.capture: self.parts.append(data)
        if self.href: self.anchor.append(data)
    def handle_endtag(self,tag):
        if tag==self.capture:
            title=' '.join(' '.join(self.parts).split())
            if tag=='h1': self.titles.insert(0,title)
            else: self.titles.append(title)
            self.capture=None
        if tag=='a' and self.href:
            self.links.append((self.href,' '.join(' '.join(self.anchor).split()))); self.href=None

def get(path):
    url=ORIGIN+path+'?lang=eng'
    req=Request(url,headers={'User-Agent':'MyFaithCurriculum/1.1 (public study resource metadata)','Accept':'text/html'})
    try:
        with urlopen(req,timeout=20) as r:
            actual=urlparse(r.geturl()); expected=urlparse(url)
            if actual.hostname!=expected.hostname or actual.path.rstrip('/')!=expected.path.rstrip('/'): return None
            p=Metadata(); p.feed(r.read(3_000_000).decode('utf-8','replace')); return p
    except Exception as e:
        print(f'Unavailable: {path}: {type(e).__name__}'); return None

def title(p):
    if not p: return None
    for raw in p.titles:
        t=re.split(r'\s+[|]\s+',raw)[0].strip()
        if 2<=len(t)<=180 and not re.search(r'for the strength of youth|church of jesus christ|gospel library|access denied|not found|just a moment|sign in|page unavailable|error|study resources',t,re.I): return t
    return None

def main():
    data=json.loads(FEED.read_text()); now=datetime.now(ZoneInfo('Europe/London')); changed=False; successes=0
    for shift in (0,1):
        y,m=divmod(now.year*12+now.month-1+shift,12); m+=1; key=f'{y}-{m:02d}'; path=f'/study/ftsoy/{y}/{m:02d}/fsy-lessons/'
        record=data['fsy'].get(key,{'title':None,'lessons':[None]*4}); record={'title':record['title'],'lessons':list(record['lessons'])}
        for i,slug in enumerate(('00-intro','01-fast-sunday','02-second-sunday','03-third-sunday','04b-fourth-sunday')):
            val=title(get(path+slug)); time.sleep(0.5)
            if val:
                if i==0: record['title']=val
                else: record['lessons'][i-1]=re.sub(r'^\d+\.\s*','',val)
                successes+=1
        if record['title'] and record!=data['fsy'].get(key): data['fsy'][key]=record; changed=True
    for y in (now.year,now.year+1):
        if str(y) in data['themes']: continue
        p=get(f'/callings/youth/{y}-youth-theme'); t=title(p)
        if t and t.lower() not in ('youth','youth theme'):
            data['themes'][str(y)]={'title':t,'reference':''}; successes+=1; changed=True
    if successes:
        checked=now.date().isoformat()
        if data.get('updated')!=checked: data['updated']=checked; changed=True
    if changed: FEED.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    if not successes: print('No verified live results; existing data retained.')
    print(f'Verified metadata responses: {successes}')
if __name__=='__main__': main()
