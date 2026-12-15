"""Export slides.md to a plain-text file a presenter can edit: per slide, the visible
text (components flattened) and the presenter notes. Usage: python3 scripts/export-text.py"""
import re, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / 'slides.md').read_text(encoding='utf-8')

# Split into slides: headmatter + body, then (frontmatter, body) pairs.
chunks = re.split(r'(?m)^---\n', src)[1:]
slides = []
for i in range(0, len(chunks) - 1, 2):
    fm, body = chunks[i], chunks[i + 1]
    slides.append((fm, body))

def attr_list(tag, name, text):
    out = []
    for m in re.finditer(rf'<{tag}\b[^>]*?:{name}="\[(.*?)\]"', text, re.S):
        out.append(m.group(1))
    return out

def flatten(body):
    notes = '\n'.join(n.strip() for n in re.findall(r'<!--(.*?)-->', body, re.S))
    b = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    b = re.sub(r'<style>.*?</style>', '', b, flags=re.S)
    lines = []

    # Structured components first: pull their data out as readable lines.
    for m in re.finditer(r'<Steps\b[^>]*:items="\[(.*?)\]"', b, re.S):
        for j, it in enumerate(re.finditer(r"\{\s*title:\s*'(.*?)'(?:,\s*text:\s*'(.*?)')?\s*\}", m.group(1)), 1):
            lines.append(f'  {j}. {it.group(1)}' + (f': {it.group(2)}' if it.group(2) else ''))
    for m in re.finditer(r'<Autocomplete\b[^>]*:steps="\[(.*?)\]"', b, re.S):
        for it in re.finditer(r"text:\s*'(.*?)',\s*chips:\s*\[(.*?)\],\s*pick:\s*(\d)", m.group(1)):
            chips = re.findall(r"'(.*?)'", it.group(2))
            lines.append(f'  [tastatură] {it.group(1)} ... sugestii: {" / ".join(chips)} (aleasă: {chips[int(it.group(3))]})')
    def pw(m):
        out = f'\n[Proiect: {m.group(1)}]'
        files = re.search(r":files=\"\[(.*?)\]\"", m.group(2))
        chats = re.search(r":chats=\"\[(.*?)\]\"", m.group(2))
        if files: out += '\nFișiere: ' + ' | '.join(re.findall(r"'(.*?)'", files.group(1)))
        if chats: out += '\nConversații: ' + ' | '.join(re.findall(r"'(.*?)'", chats.group(1)))
        return out + '\nInstrucțiuni:\n'
    b = re.sub(r'<ProjectWindow\b[^>]*name="(.*?)"([^>]*)>', pw, b)
    if '<LongChat' in b:
        lines.append('  [Ilustrație: conversație lungă. Începutul și finalul reținute, mijlocul se pierde]')

    # Labelled blocks become prefixes.
    b = re.sub(r'<FeatureCard\b[^>]*title="(.*?)"[^>]*>', r'\n* \1: ', b)
    b = re.sub(r'<Verdict\b[^>]*type="(good|bad)"(?:[^>]*label="(.*?)")?[^>]*>',
               lambda m: f"\n[{'BINE' if m.group(1)=='good' else 'GREȘIT'}{': ' + m.group(2) if m.group(2) else ''}] ", b)
    b = re.sub(r'<Callout\b[^>]*?(?:title="(.*?)")?[^>]*>', lambda m: f"\n[Notă{': ' + m.group(1) if m.group(1) else ''}] ", b)
    b = re.sub(r'<ChatWindow\b[^>]*?(?:title="(.*?)")?[^>]*>', lambda m: f"\n[Chat{': ' + m.group(1) if m.group(1) else ''}]", b)
    b = re.sub(r'<ChatMsg from="you">', '\n  Tu: ', b)
    b = re.sub(r'<ChatMsg from="ai">', '\n  AI: ', b)
    b = re.sub(r'<template #why>', '\n[De ce] ', b)
    b = re.sub(r'<template #how>', '\n[Cum] ', b)
    b = re.sub(r'<template #problem>', '\n[Problema] ', b)
    b = re.sub(r'<template #check>', '\n[Verifici] ', b)
    b = re.sub(r'<PromptPart\b[^>]*letter="(\w)"[^>]*>', r'\n  (\1) ', b)
    b = re.sub(r'<span class="flag">(.*?)</span>', r'[ROȘU: \1]', b)
    b = re.sub(r'::(left|right)::', '', b)
    b = re.sub(r'<[^>]+>', '', b)          # remaining tags
    b = html.unescape(b)
    text = []
    for l in b.split('\n'):
        l = l.strip()
        if not l: continue
        l = l.replace('**', '').replace('*', '') if not l.startswith('* ') else '* ' + l[2:].replace('**', '').replace('*', '')
        if l.startswith('|---'): continue
        text.append(l)
    # Join a label line with the text that follows it when the label line ends with ': '
    merged = []
    for l in text:
        if merged and (merged[-1].endswith(':') or re.match(r'^\[(Notă|BINE|GREȘIT|De ce|Cum|Problema|Verifici)[^\]]*\]$', merged[-1]) or merged[-1] in ('Tu:', 'AI:')) and not l.startswith(('[', '*', 'Tu:', 'AI:', '#')):
            merged[-1] = merged[-1] + ' ' + l
        else:
            merged.append(l)
    return merged + lines, notes

LAYOUT = {'cover': 'copertă', 'section': 'început de capitol', 'statement': 'mesaj principal',
          'split': 'text + ilustrație', 'default': 'conținut'}

out = [
    'PREZENTAREA "INTELIGENȚA ARTIFICIALĂ LA BIROU": TEXTUL SLIDE-URILOR ȘI NOTIȚELE',
    '',
    'Cum folosiți acest fișier:',
    '- Fiecare slide are numărul, titlul, textul de pe ecran și NOTIȚE (ce spune prezentatorul).',
    '- Modificați direct textul. Pentru o observație, scrieți pe un rând nou: >> COMENTARIU: ...',
    '- [ROȘU: ...] înseamnă text subliniat cu roșu pe slide (o greșeală sau o dată de eliminat).',
    '- (C), (O), (S)... pe slide-ul CO-STAR apar pe rând, la fiecare click.',
    '- Nu schimbați liniile cu ====, ca să putem pune modificările înapoi în prezentare.',
    '',
]
chapter = ''
for n, (fm, body) in enumerate(slides, 1):
    layout = (re.search(r'^layout:\s*(\S+)', fm, re.M) or [None, 'default'])[1]
    kicker = re.search(r'^kicker:\s*(.+)$', fm, re.M)
    number = re.search(r"^number:\s*'(\d+)'", fm, re.M)
    title = re.search(r'(?m)^# (.+)$', body)
    title = title.group(1).strip() if title else '(fără titlu)'
    text, notes = flatten(re.sub(r'(?m)^# .+$', '', body, count=1))
    head = f'SLIDE {n}'
    if number: head += f' · CAPITOLUL {number.group(1)}'
    out += ['=' * 78, f'{head} · {LAYOUT.get(layout, layout)}', '=' * 78]
    if kicker: out.append(f'Etichetă: {kicker.group(1).strip()}')
    out.append(f'TITLU: {title}')
    if text:
        out.append('')
        out.append('PE SLIDE:')
        out += [l if l.startswith('  ') else '  ' + l for l in text]
    out += ['', 'NOTIȚE:']
    for para in [p.strip() for p in notes.split('\n\n') if p.strip()] or ['(fără notițe)']:
        out.append('  ' + ' '.join(para.split()))
        out.append('')
out.append('=' * 78)
dest = ROOT / 'docs' / 'prezentare-text-si-notite.txt'
dest.write_text('\n'.join(out) + '\n', encoding='utf-8')
print(dest, len(slides), 'slides')
