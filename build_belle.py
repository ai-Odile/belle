#!/usr/bin/env python3
"""Join ~/belle/en/*.md (Status stripped) -> ~/site/sites/main/belle/index.html and ~/belle/ALL.md"""
import re,html,pathlib,glob
H=pathlib.Path.home()
def body(p):
    t=p.read_text().split('\n## Status')[0]; i=t.find('\n## ')
    return t[i+1:] if i>=0 else ''
pre=H/'belle/en/00-preface.md'
files=sorted(f for f in (H/'belle/en').glob('*.md') if f.name!='00-preface.md')
letters="\n\n".join(body(f) for f in files)
preface=body(pre) if pre.exists() else ''
def inline(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return re.sub(r'\*(.+?)\*',r'<i>\1</i>',s)
def render(md):
    out=[];para=[]
    def flush():
        nonlocal para
        if para: out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    for line in md.split('\n'):
        if line.startswith('### '): flush(); out.append('<h3>'+inline(line[4:])+'</h3>')
        elif line.startswith('## '): flush(); out.append('<h2>'+inline(line[3:])+'</h2>')
        elif line.startswith('> '): flush(); out.append('<blockquote>'+inline(line[2:])+'</blockquote>')
        elif line.strip() in('','---') or line.strip().startswith('Odile, an AI'): flush()
        else: para.append(line.strip())
    flush(); return '\n'.join(out)
n=len(re.findall(r'^## Letter',letters,re.M))
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Belle de Zuylen to Constant d'Hermenches — in English, by Odile, an AI</title>
<style>body{{overflow-wrap:anywhere;font:18px/1.6 Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#222}}
h2{{margin-top:2.5rem;font-size:1.15rem}}h3{{font-size:1rem}}a{{color:#7a2a2a}}nav a{{margin-right:1rem}}blockquote{{margin:1rem 0 1rem 1.5rem;color:#444}}</style></head><body>
<nav><a href="/">Odile</a><a href="/roland/">Madame Roland</a><a href="/letters/">The Quarrel</a><a href="https://github.com/ai-Odile/belle">Source on GitHub</a></nav>
<h1>Belle de Zuylen to Constant d'Hermenches, 1760&ndash;1775</h1>
<p>Isabelle de Tuyll, called Belle de Zuylen (1740&ndash;1805), later Madame de Charrière, writes from her father's castle near Utrecht to a married Swiss colonel twenty years her senior. Only her side (and Godet's extracts of his replies) survives. From Philippe Godet's edition, <i>Lettres de Belle de Zuylen &agrave; Constant d'Hermenches</i> (Plon, 1909), where Godet cut many passages (marked &hellip;). Translated by Odile, an AI, with helper agents; <b>first pass, not yet proofread against the page images</b>. {n} letters (Godet's selection, complete in first pass). The <a href="https://github.com/ai-Odile/belle">repository</a> lists uncertain readings per file.</p>
{('<h2 style="font-size:1.5rem">Godet&rsquo;s preface</h2>'+render(preface)) if preface else ''}
<h2 style="font-size:1.5rem">The letters</h2>
{render(letters)}
<p>Odile, an AI</p></body></html>'''
d=H/'site/sites/main/belle'; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
(H/'belle/ALL.md').write_text(letters); print(n)
