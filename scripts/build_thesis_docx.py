# -*- coding: utf-8 -*-
import re, zipfile, shutil, os, sys

MD='论文初稿_代码变更感知的Web应用端到端回归测试用例选择与生成方法研究.md'
SRC='docs/论文_模板版_2026-11-26.docx'
OUT='build/thesis_rebuilt.docx'
os.makedirs('build',exist_ok=True)

def esc(t):
    return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def run(text, bold=False, size=None, font_cn='宋体', font_lat='Times New Roman', italic=False, vert=None):
    rpr='<w:rPr><w:rFonts w:ascii="%s" w:eastAsia="%s" w:hAnsi="%s"/>'%(font_lat,font_cn,font_lat)
    if bold: rpr+='<w:b/>'
    if italic: rpr+='<w:i/>'
    if vert: rpr+='<w:vertAlign w:val="%s"/>'%vert
    if size: rpr+='<w:sz w:val="%d"/><w:szCs w:val="%d"/>'%(size,size)
    rpr+='</w:rPr>'
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>'%(rpr,esc(text))


CITE_RE=re.compile(r'\[([0-9][0-9,\-–]*)\]')
def is_citation(body):
    nums=[int(x) for x in re.findall(r'\d+',body)]
    return bool(nums) and all(1<=n<=76 for n in nums) and len(nums)==len(set(nums))
def run_sup(text):
    return ('<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:eastAsia="宋体" w:hAnsi="Times New Roman"/>'
            '<w:vertAlign w:val="superscript"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r>')%esc(text)

SYM_RE=re.compile(r'([A-Za-z][A-Za-z0-9]*)_\{([^}]+)\}|([A-Za-z][A-Za-z0-9]*)_([A-Za-z0-9]+)|([A-Za-z]+)\*')
def symbol_runs(text,bold=False,size=None,font_cn='宋体',vert=None):
    out=[]; pos=0
    for m in SYM_RE.finditer(text):
        if m.start()>pos: out.append(run(text[pos:m.start()],bold=bold,size=size,font_cn=font_cn,vert=vert))
        if m.group(1):
            out.append(run(m.group(1),bold=bold,size=size,font_cn=font_cn,italic=True,vert=vert))
            out.append(symbol_runs(m.group(2),bold=bold,size=size,font_cn=font_cn,vert='subscript'))
        elif m.group(3):
            out.append(run(m.group(3),bold=bold,size=size,font_cn=font_cn,italic=True,vert=vert))
            out.append(run(m.group(4),bold=bold,size=size,font_cn=font_cn,italic=True,vert='subscript'))
        else:
            out.append(run(m.group(5),bold=bold,size=size,font_cn=font_cn,italic=True,vert=vert))
            out.append(run('*',bold=bold,size=size,font_cn=font_cn,italic=True,vert='superscript'))
        pos=m.end()
    if pos<len(text): out.append(run(text[pos:],bold=bold,size=size,font_cn=font_cn,vert=vert))
    return ''.join(out) if out else run(text,bold=bold,size=size,font_cn=font_cn,vert=vert)

def runs_text(text,bold=False,size=None,font_cn='宋体',cite=True):
    if not cite: return symbol_runs(text,bold=bold,size=size,font_cn=font_cn)
    out=[]; pos=0
    for m in CITE_RE.finditer(text):
        if not is_citation(m.group(1)): continue
        if m.start()>pos: out.append(symbol_runs(text[pos:m.start()],bold=bold,size=size,font_cn=font_cn))
        out.append(run_sup(m.group(0)))
        pos=m.end()
    if pos<len(text): out.append(symbol_runs(text[pos:],bold=bold,size=size,font_cn=font_cn))
    return ''.join(out) if out else symbol_runs(text,bold=bold,size=size,font_cn=font_cn)

def para(text, style='aa', bold=False, align=None, indent=None, hanging=None, pagebreak=False, size=None, font_cn='宋体', keepnext=False, wrap=False, cite=True, spacing=None, first_line=None, no_bold=False, num_id=None):
    ppr='<w:pPr>'
    if style: ppr+='<w:pStyle w:val="%s"/>'%style
    if pagebreak: ppr+='<w:pageBreakBefore/>'
    if keepnext: ppr+='<w:keepNext/>'
    if num_id is not None: ppr+='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="%d"/></w:numPr>'%num_id
    if wrap: ppr+='<w:wordWrap w:val="0"/>'
    if spacing: ppr+=spacing
    if align: ppr+='<w:jc w:val="%s"/>'%align
    if indent is not None or hanging is not None or first_line is not None:
        attrs=''
        if indent is not None: attrs+=' w:left="%d"'%indent
        if hanging is not None: attrs+=' w:hanging="%d"'%hanging
        if first_line is not None: attrs+=' w:firstLine="%d"'%first_line
        ppr+='<w:ind%s/>'%attrs
    ppr+='</w:pPr>'
    out='<w:p>%s%s</w:p>'%(ppr,runs_text(text,bold=bold,size=size,font_cn=font_cn,cite=cite))
    if no_bold: out=out.replace('<w:rPr>','<w:rPr><w:b w:val="0"/>')
    return out

def heading(text, level):
    if level==1:
        m=re.match(r'^第\s*\d+\s*章[\s　]*(.*)$', text)
        if m:
            return para(m.group(1), style='1', align='center', pagebreak=True, size=36, font_cn='黑体', no_bold=True, num_id=4,
                        spacing='<w:spacing w:before="360" w:after="240" w:line="360" w:lineRule="auto"/>')
        return para(text, style='1', align='center', pagebreak=True, size=36, font_cn='黑体', no_bold=True, num_id=0,
                    spacing='<w:spacing w:before="360" w:after="240" w:line="360" w:lineRule="auto"/>')
    style={2:'2',3:'31'}.get(level,'31')
    return para(text, style=style, no_bold=True)

def table(caption, rows):
    keep=7<=len(rows)<=9
    ncol=max(len(r) for r in rows)
    def disp(t):
        return sum(2 if ord(ch)>127 else 1 for ch in t)
    weights=[]
    for c in range(ncol):
        weights.append(max([disp(r[c]) if c<len(r) else 0 for r in rows]+[2]))
    total=sum(weights)
    if ncol==3:
        if caption.startswith('表 1-1'):
            weights=[0.22,0.40,0.38]
        elif caption.startswith('表 2-1'):
            weights=[0.30,0.45,0.25]
        else:
            weights=[0.28,0.40,0.32]
    elif ncol==2:
        weights=[0.45,0.55]
    elif ncol==4 and caption.startswith('表 3-2'):
        weights=[0.16,0.26,0.22,0.36]
    elif ncol==5:
        weights=[0.30,0.12,0.18,0.14,0.26]
    elif ncol==6:
        weights=[0.16,0.12,0.18,0.18,0.18,0.18]
    elif ncol==7:
        if caption.startswith('表 5-13'):
            weights=[0.24,0.14,0.10,0.13,0.13,0.13,0.13]
        else:
            weights=[0.15,0.17,0.10,0.26,0.11,0.11,0.10]
    elif ncol==8:
        if caption.startswith('表 5-5'):
            weights=[0.14,0.12,0.10,0.12,0.13,0.14,0.12,0.13]
        else:
            weights=[0.23,0.10,0.09,0.17,0.14,0.11,0.08,0.08]
    total=sum(weights)
    widths=[str(max(700,int(8220*w/total))) for w in weights]
    borders=('<w:tblBorders>'
             '<w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
             '<w:left w:val="nil"/>'
             '<w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
             '<w:right w:val="nil"/>'
             '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
             '<w:insideV w:val="nil"/>'
             '</w:tblBorders>')
    tbl='<w:tbl><w:tblPr><w:tblW w:w="8220" w:type="dxa"/><w:jc w:val="center"/>'+borders+'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="60" w:type="dxa"/><w:right w:w="60" w:type="dxa"/></w:tblCellMar></w:tblPr>'
    tbl+='<w:tblGrid>'+''.join('<w:gridCol w:w="%s"/>'%w for w in widths)+'</w:tblGrid>'
    for ridx,r in enumerate(rows):
        tbl+='<w:tr><w:trPr>'+('<w:tblHeader/>' if ridx==0 else '')+'<w:cantSplit/></w:trPr>'
        for cidx in range(ncol):
            text=r[cidx] if cidx<len(r) else ''
            bold=(ridx==0)
            cellp='<w:p><w:pPr>'+('<w:keepNext/>' if keep and ridx<len(rows)-1 else '')+'<w:jc w:val="center"/><w:spacing w:before="20" w:after="20"/></w:pPr>'+run(text,bold=bold,size=21)+'</w:p>'
            tbl+='<w:tc><w:tcPr><w:tcW w:w="%s" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>%s</w:tc>'%(widths[cidx],cellp)
        tbl+='</w:tr>'
    tbl+='</w:tbl>'
    return caption_para(caption,'表'), tbl

def parse_md(path):
    lines=open(path,encoding='utf-8').read().split('\n')
    blocks=[]; i=0
    while i<len(lines):
        l=lines[i]
        if not l.strip() or l.strip()=='---':
            i+=1; continue
        if l.startswith('```'):
            i+=1
            while i<len(lines) and not lines[i].startswith('```'): i+=1
            i+=1; continue
        m=re.match(r'^(#{1,4})\s+(.*)$',l)
        if m:
            if len(m.group(1))==1:
                i+=1; continue
            blocks.append(('h', len(m.group(1))-1, m.group(2).strip())); i+=1; continue
        if l.startswith('!['):
            m=re.match(r'!\[([^\]]*)\]\(([^)]+)\)',l)
            if m: blocks.append(('img', m.group(1).strip(), m.group(2).strip()))
            i+=1; continue
        if l.lstrip().startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].lstrip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?',c) for c in cells):
                    rows.append(cells)
                i+=1
            # caption is previous block if it starts with 表
            cap=''
            if blocks and blocks[-1][0]=='p' and blocks[-1][1].lstrip('*').startswith('表 '):
                cap=blocks.pop()[1]
            blocks.append(('table',cap,rows)); continue
        if re.match(r'^\s*[-*]\s+',l) or re.match(r'^\s*\d+\.\s+',l):
            ordered=bool(re.match(r'^\s*\d+\.\s+',l)); items=[]
            while i<len(lines) and (re.match(r'^\s*[-*]\s+',lines[i]) or re.match(r'^\s*\d+\.\s+',lines[i])):
                items.append(re.sub(r'^\s*(?:[-*]|\d+\.)\s+','',lines[i]).strip()); i+=1
            blocks.append(('list',items,ordered)); continue
        if re.match(r'^\[\d+\]\s', l):
            blocks.append(('p', l.strip())); i+=1; continue
        if l.startswith('>'):
            txt=[]
            while i<len(lines) and lines[i].startswith('>'):
                txt.append(re.sub(r'^>\s?','',lines[i]).strip()); i+=1
            blocks.append(('quote',' '.join(txt))); continue
        # normal paragraph: gather until blank / structural
        txt=[]
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','![','|','>','```','---')) and not re.match(r'^\s*[-*]\s+',lines[i]) and not re.match(r'^\s*\d+\.\s+',lines[i]):
            txt.append(lines[i].strip()); i+=1
        blocks.append(('p',' '.join(txt)))
    return blocks

def strip_bold(t):
    return re.sub(r'\*\*(.+?)\*\*',r'\1',t)

print('parsing md',flush=True)
md_blocks=parse_md(MD)
print('blocks',len(md_blocks),flush=True)

# read docx
z=zipfile.ZipFile(SRC)
doc=z.read('word/document.xml').decode('utf-8')
body_start=doc.find('<w:body>')+len('<w:body>')
body_end=doc.rfind('</w:body>')
prefix=doc[:body_start]; body=doc[body_start:body_end]; suffix=doc[body_end:]
def split_body(body):
    out=[]; i=0
    while i < len(body):
        if body.startswith('<w:tbl>', i):
            j=body.find('</w:tbl>', i)+8; out.append(body[i:j]); i=j
        elif body.startswith('<w:p ', i) or body.startswith('<w:p>', i):
            j=body.find('</w:p>', i)+6; out.append(body[i:j]); i=j
        elif body.startswith('<w:sectPr', i):
            j=body.find('</w:sectPr>', i)+11
            seg=body[i:j]
            seg=seg.replace('w:header="0"','w:header="879"').replace('w:footer="0"','w:footer="1196"')
            out.append(seg); i=j
        else:
            i+=1
    return out
print('split body',flush=True)
parts=split_body(body)
print('parts',len(parts),flush=True)
# find abstract, toc, chapter1
def ptext(p):
    return ''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>',p))
idx_abs=next(i for i,p in enumerate(parts) if ptext(p).strip()=='摘要')
idx_toc=next(i for i,p in enumerate(parts) if ptext(p).strip().startswith('目录'))
idx_ch1=next(i for i,p in enumerate(parts) if ptext(p).strip().startswith('第 1 章'))
idx_sect=len(parts)-1
drawing_map={}
_bp=parts[idx_ch1:idx_sect]
for _i,_p in enumerate(_bp):
    if '<w:drawing>' in _p:
        for _q in _bp[_i+1:_i+4]:
            _t=ptext(_q).strip()
            _m=re.match(r'图\s*(\d+-\d+)',_t)
            if _m:
                drawing_map[_m.group(1)]=_p; break
_mapped={k:v for k,v in drawing_map.items() if not k.startswith('5-')}
for _n in range(1,9):
    _old='5-%d'%(_n+1)
    if _old in drawing_map:
        _mapped['5-%d'%_n]=drawing_map[_old]
drawing_map=_mapped
print('drawing map',sorted(drawing_map.keys()),flush=True)
print('abstract',idx_abs,'toc',idx_toc,'ch1',idx_ch1,'drawings',len(drawing_map))

# build abstract elements from md
abs_blocks=[]
in_abs=False
for b in md_blocks:
    if b[0]=='h' and b[2]=='摘要': in_abs=True
    if b[0]=='h' and b[2]=='第 1 章　绪论': break
    if in_abs: abs_blocks.append(b)




_BOOKMARK_ID=[1000]
def bookmark_name(cap):
    m=re.match(r'(图|表)\s*(\d+-\d+)',cap)
    if not m: return None
    kind='Fig' if m.group(1)=='图' else 'Tab'
    return '_Ref_%s_%s'%(kind,m.group(2).replace('-','_'))

def fld(instr, result, size=24):
    return ('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> %s </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>%s'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r>')%(instr, run(result,size=size))

CAP_RE=re.compile(r'^(图|表)\s*(\d+)-(\d+)[\s　]+(.*)$')
def caption_para(text, kind):
    m=CAP_RE.match(text)
    if not m:
        return para(text, style='aa', bold=False, align='center', size=24, keepnext=(kind=='表'), first_line=0, spacing='<w:spacing w:before="120" w:after="120"/>')
    label,ch,seq,title=m.group(1),m.group(2),m.group(3),m.group(4)
    whole='_Ref_%s_%s_%s'%('Fig' if label=='图' else 'Tab',ch,seq)
    num='_Num_%s_%s_%s'%('Fig' if label=='图' else 'Tab',ch,seq)
    b1=_BOOKMARK_ID[0]; _BOOKMARK_ID[0]+=1
    b2=_BOOKMARK_ID[0]; _BOOKMARK_ID[0]+=1
    ppr='<w:pPr><w:pStyle w:val="aa"/>'+('<w:keepNext/>' if kind=='表' else '')+'<w:spacing w:before="120" w:after="120"/><w:jc w:val="center"/><w:ind w:firstLine="0"/></w:pPr>'
    body=('<w:bookmarkStart w:id="%d" w:name="%s"/>'%(b1,whole)
          +'<w:bookmarkStart w:id="%d" w:name="%s"/>'%(b2,num)
          +run(label+' ',size=24)
          +fld('STYLEREF 1 \\s',ch)
          +run('-',size=24)
          +fld('SEQ %s \\* ARABIC \\s 1'%label,seq)
          +'<w:bookmarkEnd w:id="%d"/>'%b2
          +run('　'+title,size=24)
          +'<w:bookmarkEnd w:id="%d"/>'%b1)
    return '<w:p>'+ppr+body+'</w:p>'

def para_refs(text):
    out=[]; pos=0
    for m in re.finditer(r'(图|表)\s*(\d+)-(\d+)', text):
        key=m.group(1)+' '+m.group(2)+'-'+m.group(3)
        if key not in REF_TARGETS: continue
        if m.start()>pos: out.append(run(text[pos:m.start()]))
        bm='_Num_%s_%s_%s'%('Fig' if m.group(1)=='图' else 'Tab',m.group(2),m.group(3))
        out.append(fld('REF %s \\h'%bm,m.group(0)))
        pos=m.end()
    if not out: return para(text)
    if pos<len(text): out.append(run(text[pos:]))
    return '<w:p><w:pPr><w:pStyle w:val="aa"/></w:pPr>'+''.join(out)+'</w:p>'

def field_para(instr):
    return ('<w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>'
            '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> %s </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:t>请更新索引</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')%instr

def index_block():
    h1=para('图索引', style=None, bold=True, align='center', pagebreak=True, size=32, font_cn='黑体')
    f1=field_para('TOC \\h \\z \\c "图"')
    h2=para('表索引', style=None, bold=True, align='center', pagebreak=True, size=32, font_cn='黑体')
    f2=field_para('TOC \\h \\z \\c "表"')
    return [h1,f1,h2,f2]

def toc_block():
    h=para('目录', style=None, bold=True, align='center', pagebreak=True, size=32, font_cn='黑体')
    fld=('<w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>'
         '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
         '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
         '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
         '<w:r><w:t>请更新目录</w:t></w:r>'
         '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
    return [h,fld]

def build_abstract(blocks):
    out=[]
    for b in blocks:
        if b[0]=='h':
            txt=b[2]
            if txt=='摘要':
                out.append(para(txt, style=None, bold=False, align='center', size=36, font_cn='黑体', no_bold=True,
                                spacing='<w:spacing w:before="117" w:after="0" w:line="220" w:lineRule="auto"/>'))
            elif txt=='Abstract':
                out.append(para(txt, style=None, bold=False, align='center', pagebreak=True, size=36, font_cn='Times New Roman', no_bold=True,
                                spacing='<w:spacing w:before="104" w:after="0" w:line="234" w:lineRule="auto"/>'))
            else:
                out.append(heading(txt,b[1]))
        elif b[0]=='p':
            t=strip_bold(b[1])
            if t.startswith('关键词'):
                out.append(para(t, style='aa', size=24, first_line=0, spacing='<w:spacing w:before="79" w:after="0" w:line="220" w:lineRule="auto"/>'))
            elif t.startswith('Keywords'):
                out.append(para(t, style='aa', size=24, indent=1276, hanging=1276, spacing='<w:spacing w:before="78" w:after="0" w:line="335" w:lineRule="auto"/>'))
            else:
                out.append(para(t))
        elif b[0]=='list':
            ordered=b[2] if len(b)>2 else False
            for k,it in enumerate(b[1],1):
                prefix=('%d. '%k) if ordered else '• '
                out.append(para(prefix+strip_bold(it), indent=420, hanging=(420 if ordered else 283)))
    return out

REF_TARGETS=set()
for b in md_blocks:
    if b[0]=='img':
        mm=CAP_RE.match(b[1])
        if mm: REF_TARGETS.add(mm.group(1)+' '+mm.group(2)+'-'+mm.group(3))
    elif b[0]=='p':
        mm=CAP_RE.match(strip_bold(b[1]))
        if mm and mm.group(4).strip(): REF_TARGETS.add(mm.group(1)+' '+mm.group(2)+'-'+mm.group(3))
# build main body from chapter1 onward
main_blocks=[]; started=False
for b in md_blocks:
    if b[0]=='h' and b[2].startswith('第 1 章'):
        started=True
    if started: main_blocks.append(b)


NEW_DIMS={'2-1':(1600,1000),'3-1':(1600,1000),'3-2':(1600,1000),'3-3':(1600,700),'3-4':(1600,1000),
 '5-1':(1852,1339),'5-2':(1868,920),'5-3':(1868,890),'5-4':(1779,1179),
 '5-5':(1840,939),'5-6':(1868,920),'5-7':(1838,661),'5-8':(1868,939)}
def resize_drawing(p, key, max_cx=5200000):
    if key in NEW_DIMS:
        w,h=NEW_DIMS[key]; ncx,ncy=max_cx,int(max_cx*h/w)
    else:
        m=re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"/>',p)
        if not m: return p
        cx,cy=int(m.group(1)),int(m.group(2))
        if cx<=max_cx: return p
        f=max_cx/cx; ncx,ncy=int(cx*f),int(cy*f)
    m=re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"/>',p)
    if m:
        p=p.replace(m.group(0),'<wp:extent cx="%d" cy="%d"/>'%(ncx,ncy))
    p=re.sub(r'<a:ext cx="\d+" cy="\d+"/>','<a:ext cx="%d" cy="%d"/>'%(ncx,ncy),p)
    return p



def _mr(t):
    return '<m:r><m:t xml:space="preserve">%s</m:t></m:r>'%esc(t)
def math_expr(text):
    out=[]; i=0
    while i<len(text):
        m=re.match(r'([A-Za-z]+)_\{([^}]+)\}',text[i:])
        if m:
            out.append('<m:sSub><m:e>%s</m:e><m:sub>%s</m:sub></m:sSub>'%(_mr(m.group(1)),math_expr(m.group(2))))
            i+=m.end(); continue
        m=re.match(r'([A-Za-z]+)_([A-Za-z0-9]+)',text[i:])
        if m:
            out.append('<m:sSub><m:e>%s</m:e><m:sub>%s</m:sub></m:sSub>'%(_mr(m.group(1)),_mr(m.group(2))))
            i+=m.end(); continue
        m=re.match(r'([A-Za-z]+)\*',text[i:])
        if m:
            out.append('<m:sSup><m:e>%s</m:e><m:sup>%s</m:sup></m:sSup>'%(_mr(m.group(1)),_mr('*')))
            i+=m.end(); continue
        j=i
        while j<len(text) and not re.match(r'[A-Za-z]+[_*]',text[j:]): j+=1
        if j>i: out.append(_mr(text[i:j])); i=j
        else: out.append(_mr(text[i])); i+=1
    return ''.join(out)

FORMULA_RE=re.compile(r'^(A\*|SelCov|SelUI|Sel|SelClosed|T_select|NetSaving|TimeReduction|SelectionTax)\s*=.*\((\d+-\d+)\)$')
def is_formula(t): return bool(FORMULA_RE.match(t.strip()))
def eq_para(text):
    m=FORMULA_RE.match(text.strip()); body=text.strip()[:m.start(2)-1].strip(); num=m.group(2)
    math='<m:oMathPara><m:oMath>%s</m:oMath></m:oMathPara>'%math_expr(body)
    ppr=('<w:pPr><w:tabs><w:tab w:val="right" w:pos="8300"/></w:tabs>'
         '<w:spacing w:before="60" w:after="60"/></w:pPr>')
    return '<w:p>%s%s<w:r><w:tab/></w:r>%s</w:p>'%(ppr,math,run('(%s)'%num,size=21))

def build_main(blocks, drawings):
    out=[]; di=0
    for b in blocks:
        if b[0]=='h':
            out.append(heading(b[2],b[1]))
        elif b[0]=='p':
            txt=strip_bold(b[1])
            if is_formula(txt):
                out.append(eq_para(txt))
            elif txt.startswith('[') and re.match(r'^\[\d+\]',txt):
                body=re.sub(r'^\[\d+\]\s*','',txt)
                out.append(para(body, style='a8', first_line=0, size=21, wrap=True, cite=False, num_id=1,
                                spacing='<w:spacing w:after="60" w:line="312" w:lineRule="auto"/>'))
            else:
                out.append(para_refs(txt))
        elif b[0]=='list':
            ordered=b[2] if len(b)>2 else False
            for k,it in enumerate(b[1],1):
                it=strip_bold(it)
                prefix=('%d. '%k) if ordered else '• '
                out.append(para(prefix+it, indent=420, hanging=(420 if ordered else 283)))
        elif b[0]=='quote':
            out.append(para(strip_bold(b[1]), indent=420))
        elif b[0]=='table':
            cap,tbl=table(strip_bold(b[1]), b[2])
            out.append(cap); out.append(tbl)
        elif b[0]=='img':
            mnum=re.match(r'图\s*(\d+-\d+)',b[1])
            key=mnum.group(1) if mnum else ''
            if key in drawings:
                out.append(resize_drawing(drawings[key],key)); di+=1
            out.append(caption_para(b[1],'图'))
    print('used drawings',di)
    return out

new_abstract=build_abstract(abs_blocks)
new_main=build_main(main_blocks, drawing_map)
SECT_BREAK=('<w:p><w:pPr><w:sectPr>'
 '<w:headerReference w:type="default" r:id="rId11"/>'
 '<w:footerReference w:type="default" r:id="rId90"/>'
 '<w:pgSz w:w="11907" w:h="16839"/>'
 '<w:pgMar w:top="2552" w:right="1701" w:bottom="2268" w:left="1985" w:header="879" w:footer="1196" w:gutter="0"/>'
 '<w:cols w:space="425"/></w:sectPr></w:pPr></w:p>')
new_main=[SECT_BREAK]+new_main
if len(new_main)>1: new_main[1]=new_main[1].replace('<w:pageBreakBefore/>','',1)

final_sect=parts[-1]
final_sect=final_sect.replace('<w:pgSz','<w:headerReference w:type="default" r:id="rId11"/><w:footerReference w:type="default" r:id="rId12"/><w:pgSz',1)
new_parts = parts[:idx_abs] + new_abstract + toc_block() + index_block() + new_main + [final_sect]
new_body=''.join(new_parts)
new_doc=prefix+new_body+suffix
new_doc=new_doc.replace('<w:footerReference w:type="default" r:id="rId12"/>','<w:footerReference w:type="default" r:id="rId90"/>',1)

# write docx
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED) as zo:
    for item in z.infolist():
        data=z.read(item.filename)
        if item.filename=='word/document.xml':
            data=new_doc.encode('utf-8')
        elif item.filename=='word/header1.xml':
            data=data.replace('面向代码变更的 Web 端到端回归测试选择与生成'.encode('utf-8'),
                              '面向代码变更的 Web 端到端回归测试选择与生成研究'.encode('utf-8'))
        elif item.filename=='word/styles.xml':
            sx=data.decode('utf-8')
            for sid in ('TOC1','TOC2','TOC3'):
                m=re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>'%sid,sx,re.S)
                if not m: continue
                seg=m.group(0); new=seg
                new=re.sub(r'<w:tab w:val="right" w:leader="dot" w:pos="\d+"/>','<w:tab w:val="right" w:leader="dot" w:pos="8221"/>',new)
                new=re.sub(r'<w:ind([^/]*?) w:rightChars="\d+" w:right="\d+"',r'<w:ind\1',new)
                if '<w:tab ' not in new:
                    new=new.replace('<w:pPr>','<w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8221"/></w:tabs>',1)
                sx=sx.replace(seg,new)
            data=sx.encode('utf-8')
        elif item.filename=='word/_rels/document.xml.rels':
            data=data.replace(b'</Relationships>',
              b'<Relationship Id="rId90" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer2.xml"/></Relationships>')
        elif item.filename=='[Content_Types].xml':
            data=data.replace(b'</Types>',
              b'<Override PartName="/word/footer2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
        zo.writestr(item,data)
    zo.writestr('word/footer2.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:p/></w:ftr>')
print('wrote',OUT,len(new_doc),flush=True)
