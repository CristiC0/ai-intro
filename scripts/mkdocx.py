"""Minimal .docx writer for the demo kit. Usage: python3 scripts/mkdocx.py in.txt out.docx

Line markup:
  # title            ## heading         - bullet          1. numbered (kept as typed)
  ^^ centred line    >> right-aligned   --- horizontal rule
  _italic line_      (blank line)       paragraph break
  **bold** works inside any line. Lines ending in two spaces join the next line
  in the same paragraph with a line break.
"""
import re
import sys
import zipfile
from xml.sax.saxutils import escape

CT = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''
RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''
FONT = 'Times New Roman'


def runs(text, size=24, bold=False, italic=False):
    out = []
    for i, part in enumerate(re.split(r'\*\*', text)):
        if not part:
            continue
        b = bold or i % 2 == 1
        rpr = (f'<w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
               f'{"<w:b/>" if b else ""}{"<w:i/>" if italic else ""}<w:sz w:val="{size}"/></w:rPr>')
        pieces = part.split('\n')
        for j, p in enumerate(pieces):
            if j:
                out.append(f'<w:r>{rpr}<w:br/></w:r>')
            out.append(f'<w:r>{rpr}<w:t xml:space="preserve">{escape(p)}</w:t></w:r>')
    return ''.join(out)


def para(line):
    ppr, size, bold, italic = [], 24, False, False
    after = 120
    if line == '---':
        return ('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="1" w:color="444444"/>'
                '</w:pBdr><w:spacing w:after="200"/></w:pPr></w:p>')
    if line.startswith('# '):
        line, size, bold, after = line[2:], 30, True, 200
        ppr.append('<w:jc w:val="center"/>')
    elif line.startswith('## '):
        line, size, bold = line[3:], 26, True
        ppr.append('<w:spacing w:before="240"/>')
    elif line.startswith('^^ '):
        line = line[3:]
        ppr.append('<w:jc w:val="center"/>')
        after = 0
    elif line.startswith('>> '):
        line = line[3:]
        ppr.append('<w:ind w:left="5000"/>')
        after = 0
    elif line.startswith('- '):
        line = '• ' + line[2:]
        ppr.append('<w:ind w:left="567" w:hanging="283"/>')
        after = 60
    elif re.match(r'^\d+\. ', line):
        ppr.append('<w:ind w:left="567" w:hanging="283"/>')
        after = 60
    else:
        ppr.append('<w:ind w:firstLine="567"/><w:jc w:val="both"/>' if not line.startswith('_') else '')
    if line.startswith('_') and line.endswith('_') and len(line) > 1:
        line, italic, size = line[1:-1], True, 20
    spacing = f'<w:spacing w:after="{after}" w:line="276" w:lineRule="auto"/>'
    return f'<w:p><w:pPr>{spacing}{"".join(ppr)}</w:pPr>{runs(line, size, bold, italic)}</w:p>'


def build(src, dst):
    raw = open(src, encoding='utf-8').read().split('\n')
    lines, buf = [], None
    for l in raw:
        if buf is not None:
            buf += '\n' + l.rstrip()
            if not l.endswith('  '):
                lines.append(buf); buf = None
            continue
        if l.endswith('  ') and l.strip():
            buf = l.rstrip()
            continue
        if l.strip():
            lines.append(l.rstrip())
    if buf:
        lines.append(buf)
    body = ''.join(para(l) for l in lines)
    doc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           f'<w:body>{body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
           '<w:pgMar w:top="1134" w:right="851" w:bottom="1134" w:left="1701"/></w:sectPr></w:body></w:document>')
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', CT)
        z.writestr('_rels/.rels', RELS)
        z.writestr('word/document.xml', doc)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
