# -*- coding: utf-8 -*-
import os
W,H=1600,1000
OUT_DIR=os.path.join('docs','图片样张','生成图')
os.makedirs(OUT_DIR,exist_ok=True)
FONT="PingFang SC, Noto Sans CJK SC, sans-serif"
COL={'blue':'#3B82F6','blueL':'#DBEAFE','blueBg':'#F3F8FE',
     'green':'#10B981','greenL':'#D1FAE5','greenBg':'#ECFDF5',
     'orange':'#F59E0B','orangeL':'#FEF3C7','orangeBg':'#FFF8EE',
     'purple':'#8B5CF6','purpleL':'#EDE9FE','purpleBg':'#FAF5FF',
     'gray':'#64748B','grayL':'#F1F5F9','ink':'#0F172A','sub':'#64748B'}

class SVG:
    def __init__(self,w=W,h=H): self.w,self.h,self.p=w,h,[]; self.fs=1.35
    def add(self,s): self.p.append(s)
    def rect(self,x,y,w,h,fill='#fff',stroke='#D7DEE8',sw=2,rx=16,dash=None,shadow=True):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        sh=' filter="url(#shadow)"' if shadow else ''
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{sh}/>')
    def text(self,x,y,s,size=22,fill=None,weight='400',anchor='middle'):
        fill=fill or COL['ink']
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size*self.fs:.0f}" font-weight="{weight}" fill="{fill}">{s}</text>')
    def line(self,x1,y1,x2,y2,color=None,sw=3,dash=None,arrow=True):
        color=color or COL['gray']; d=f' stroke-dasharray="{dash}"' if dash else ''
        m=' marker-end="url(#arrow)"' if arrow else ''
        self.add(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{sw}" fill="none"{d}{m}/>')
    def curve(self,path,color=None,sw=3,dash=None,arrow=True):
        color=color or COL['gray']; d=f' stroke-dasharray="{dash}"' if dash else ''
        m=' marker-end="url(#arrow)"' if arrow else ''
        self.add(f'<path d="{path}" stroke="{color}" stroke-width="{sw}" fill="none"{d}{m}/>')
    def circle(self,cx,cy,r,fill,stroke='none',sw=0):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def icon(self,cx,cy,r,light,path):
        self.circle(cx,cy,r,light)
        self.add(f'<g transform="translate({cx-14},{cy-14})" stroke="#334155" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">{path}</g>')
    def card(self,x,y,w,h,title,sub='',accent=None,icon='db',fill='#fff',tsize=26,ssize=18):
        accent=accent or COL['blue']
        self.rect(x,y,w,h,fill=fill,stroke='#D7DEE8',rx=16,shadow=True)
        self.add(f'<rect x="{x}" y="{y+8}" width="8" height="{h-16}" rx="4" fill="{accent}"/>')
        self.icon(x+54,y+h/2,26,LIGHT.get(accent,COL['blueL']),ICONS[icon])
        self.text(x+96,y+h/2-4 if sub else y+h/2+8,title,tsize,COL['ink'],'600','start')
        if sub: self.text(x+96,y+h/2+28,sub,ssize,COL['sub'],'400','start')
    def group(self,x,y,w,h,label,color,dash='10 8',fill=None,label_dy=36):
        fill=fill or '#fff'
        self.rect(x,y,w,h,fill=fill,stroke=color,sw=3,rx=28,dash=dash,shadow=False)
        self.text(x+32,y+label_dy,label,22,color,'700','start')
    def pill(self,x,y,w,h,text,color):
        self.rect(x,y,w,h,fill=LIGHT.get(color,'#F1F5F9'),stroke=color,sw=2,rx=h/2,shadow=False)
        self.text(x+w/2,y+h/2+7,text,20,COL['ink'],'600')
    def save(self,name):
        head=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
        defs='''<defs><filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.10"/></filter><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#64748B"/></marker></defs>'''
        tail=f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>'+''.join(self.p)+'</svg>'
        open(os.path.join(OUT_DIR,name),'w',encoding='utf-8').write(head+defs+tail)

LIGHT={COL['blue']:COL['blueL'],COL['green']:COL['greenL'],COL['orange']:COL['orangeL'],COL['purple']:COL['purpleL']}
ICONS={
'db':'<path d="M4 6c0-2 5-3 10-3s10 1 10 3-5 3-10 3S4 8 4 6z"/><path d="M4 6v14c0 2 5 3 10 3s10-1 10-3V6"/><path d="M4 13c0 2 5 3 10 3s10-1 10-3"/>',
'doc':'<path d="M6 3h12l4 4v18H6z"/><path d="M18 3v6h6"/><path d="M10 12h8M10 16h8M10 20h5"/>',
'branch':'<circle cx="6" cy="6" r="3"/><circle cx="6" cy="22" r="3"/><circle cx="22" cy="14" r="3"/><path d="M6 9v10M9 6h6a4 4 0 0 1 4 4v1"/>',
'play':'<circle cx="14" cy="14" r="11"/><path d="M11 9l8 5-8 5z"/>',
'filter':'<path d="M3 5h22l-8 9v8l-6 3v-11z"/>',
'wrench':'<path d="M21 4a6 6 0 0 0-8 8L4 21l3 3 9-9a6 6 0 0 0 8-8l-4 4-4-1-1-4z"/>',
'plus':'<circle cx="14" cy="14" r="11"/><path d="M14 8v12M8 14h12"/>',
'chart':'<path d="M4 22V4M4 22h22"/><path d="M8 18v-5M13 18v-9M18 18v-3M23 18v-7"/>',
'gear':'<circle cx="14" cy="14" r="4"/><path d="M14 3v3M14 22v3M3 14h3M22 14h3M6 6l2 2M20 20l2 2M22 6l-2 2M8 20l-2 2"/>',
'search':'<circle cx="12" cy="12" r="7"/><path d="M17 17l7 7"/>',
'check':'<path d="M4 12l6 6L24 6"/>',
}

# ---------- Fig 2-1 ----------
def fig21():
    s=SVG()
    # axes
    s.line(170,840,1500,840,COL['gray'],3)
    s.line(170,840,170,140,COL['gray'],3)
    s.text(835,900,'代码变更感知程度',24,COL['sub'],'600')
    s.add('<g transform="translate(95,490) rotate(-90)">')
    s.text(0,0,'测试层级与上下文',24,COL['sub'],'600')
    s.add('</g>')
    # x labels
    for x,t in [(420,'A0 无变更'),(800,'A1 文件/方法级'),(1180,'A2 变更定向')]:
        s.text(x,800,t,20,COL['sub'],'600')
    s.text(190,220,'B1 浏览器 E2E',20,COL['sub'],'600','start')
    s.text(190,500,'B0 单元/组件',20,COL['sub'],'600','start')
    cards=[
        (300,240,360,170,'端到端生成与修复','不读取代码变更','#60A5FA','play',19),
        (700,240,360,170,'文件级 E2E 迁移','相邻方向，机制未细化','#FBBF24','branch',20),
        (1100,240,360,170,'本文方法','选择 + 缺口生成','#10B981','check',22),
        (300,520,360,170,'通用生成与修复','与具体代码变更无关','#94A3B8','plus',19),
        (700,520,360,170,'经典 RTS','源码/依赖级，方法成熟','#94A3B8','db',21),
        (1100,520,360,170,'变更感知生成与修复','停在单元/接口层','#A78BFA','gear',18),
    ]
    for x,y,w,h,t,sub,c,ic,ts in cards:
        s.card(x,y,w,h,t,sub,c,ic,fill='#fff',tsize=ts,ssize=15)
    # highlight target
    s.rect(1088,228,384,194,fill='none',stroke=COL['green'],sw=4,rx=22,dash='8 6',shadow=False)
    s.text(1265,205,'研究空白',20,COL['green'],'700')
    s.save('fig2_1_quadrants.svg')

# ---------- Fig 3-1 ----------
def fig31():
    s=SVG()
    s.text(250,50,'输入',30,COL['ink'],'700')
    s.text(800,50,'DiffE2E 主链路',30,COL['ink'],'700')
    s.text(1425,50,'输出',30,COL['ink'],'700')
    for y,t,sub,c,ic in [(110,'旧版本','提供覆盖映射',COL['blue'],'db'),(300,'代码变更','本次变更与变更实体',COL['purple'],'branch'),(490,'新版本','运行与分诊环境',COL['green'],'play')]:
        s.card(60,y,380,150,t,sub,c,ic,fill='#F8FAFC')
    s.group(500,90,760,650,'选择与生成闭环',COL['blue'],fill=COL['blueBg'],label_dy=46)
    for x,y,t,sub,c,ic in [(540,170,'测试—代码图','测试与源码实体映射',COL['blue'],'branch'),(900,170,'语义界面差分','源码变更到界面锚点',COL['purple'],'branch'),(540,340,'运行分诊','失败归类与修复候选',COL['orange'],'gear'),(900,340,'缺口生成','未覆盖变更的定向生成',COL['green'],'plus'),(720,510,'选择集与回填','安全选测，新测试回填',COL['blue'],'filter')]:
        s.card(x,y,320,130,t,sub,c,ic,fill='#fff',ssize=13)
    s.line(860,235,900,235); s.line(860,405,900,405)
    s.line(700,300,700,340); s.line(1060,300,1060,340)
    s.line(700,470,760,510); s.line(1060,470,1000,510)
    s.card(1280,300,290,160,'目标测试集','通过或修复通过',COL['green'],'play',fill=COL['greenBg'])
    s.line(1040,575,1240,575,COL['gray'],3)
    s.line(1240,575,1240,380,COL['gray'],3)
    s.line(1240,380,1280,380,COL['gray'],3)
    s.line(1425,460,1425,700,COL['green'],3,'8 6',arrow=False)
    s.line(1425,700,250,700,COL['green'],3,'8 6',arrow=False)
    s.line(250,700,250,640,COL['green'],3,'8 6',arrow=True)
    s.text(900,672,'回填：新测试并入测试集',18,'#047857','600')
    s.group(500,790,760,150,'评估基准（仅用于评估）',COL['orange'],fill=COL['orangeBg'])
    s.text(560,855,'新旧版本可观测结果差异',20,COL['ink'],'400','start')
    s.text(560,890,'不参与选择、修复与生成',20,COL['sub'],'400','start')
    s.icon(1180,865,28,COL['orangeL'],ICONS['chart'])
    s.line(880,740,880,790,'#94A3B8',3,'8 6')
    s.save('fig3_1_arch.svg')

# ---------- Fig 3-2 ----------
def fig32():
    s=SVG()
    inputs=[(80,'旧版本'),(420,'代码变更'),(760,'新版本'),(1100,'测试集 T')]
    for x,t in inputs:
        s.pill(x,100,280,54,t,COL['blue'])
    steps=[
        (50,'①','建立覆盖映射','记录动态边',COL['blue'],'db'),
        (360,'②','分析代码变更','定位变更实体',COL['purple'],'branch'),
        (670,'③','选择相关测试','两臂取并集',COL['blue'],'filter'),
        (980,'④','运行与分诊','失败后轻量修复',COL['orange'],'wrench'),
        (1290,'⑤','缺口生成','生成未覆盖用例',COL['green'],'plus'),
    ]
    for x,num,title,sub,c,ic in steps:
        s.card(x,260,280,190,title,sub,c,ic,fill='#fff',tsize=22,ssize=16)
        s.circle(x+30,260,22,c,'#fff',2)
        s.text(x+30,268,num,22,'#fff','700')
    for x in [330,640,950,1260]:
        s.line(x,355,x+30,355,COL['gray'],3)
    # feedback
    s.curve('M1380,460 C1380,600 300,620 220,470',COL['green'],3,'10 8')
    s.text(800,600,'回填：修复或生成通过的测试并入 T，下一轮重新建边',20,'#047857','600')
    s.group(70,680,1460,170,'评估侧（仅用于评估，不参与选择与生成）',COL['orange'],fill=COL['orangeBg'],label_dy=46)
    s.text(120,772,'旧版本与新版本全量执行',22,COL['ink'],'600','start')
    s.text(120,808,'对比可观测结果，得到经验受影响集',22,COL['sub'],'400','start')
    s.icon(1400,780,30,COL['orangeL'],ICONS['chart'])
    s.line(800,630,800,680,'#94A3B8',3,'8 6')
    s.save('fig3_2_loop.svg')

# ---------- Fig 3-3 ----------
def fig33():
    s=SVG()
    s.group(50,90,700,560,'（a）二部投影',COL['blue'],fill=COL['blueBg'])
    s.card(90,260,300,200,'购物车测试','执行过购物车模块',COL['blue'],'play',fill='#fff',tsize=24,ssize=17)
    ents=[('文件','购物车模块',COL['blue'],'doc'),('函数','render()',COL['purple'],'gear'),('路由','/cart',COL['orange'],'branch'),('组件','购物车页面',COL['green'],'check'),('标识 cart-add','界面节点',COL['blue'],'search')]
    for i,(typ,name,c,ic) in enumerate(ents):
        y=110+i*105
        s.card(430,y,280,82,name,typ,c,ic,fill='#fff',tsize=22,ssize=16)
    for i in range(5):
        y=110+i*105+41
        s.line(390,360,430,y,COL['blue'] if i!=4 else COL['purple'],2.5,'6 4' if i==4 else None)
    s.text(80,635,'实线：动态边    虚线：界面边',15,COL['sub'],'400','start')
    s.group(800,90,750,560,'（b）增量更新',COL['green'],fill=COL['greenBg'])
    pipe=[(840,'变更实体集 Δ'),(1080,'反向索引'),(1320,'触达测试集')]
    for i,(x,t) in enumerate(pipe):
        s.pill(x,140,220,56,t,COL['green'])
        if i<2: s.line(x+220,168,x+240,168,COL['gray'],3)
    s.card(840,260,300,110,'重解析文件','更新结构与界面边',COL['blue'],'doc',fill='#fff',tsize=22,ssize=16)
    s.card(1180,260,300,110,'重插桩触达','更新执行与导航边',COL['orange'],'play',fill='#fff',tsize=22,ssize=16)
    s.card(1010,430,300,110,'其余边复用','新映射与旧映射一致',COL['green'],'check',fill='#fff',tsize=22,ssize=16)
    s.line(1140,315,1180,315,COL['gray'],3); s.line(1330,370,1160,426,COL['gray'],3)
    s.text(1175,580,'重建只与变更规模成正比',20,COL['sub'],'600')
    s.h=700
    s.save('fig3_3_mapper.svg')

# ---------- Fig 3-4 ----------
def fig34():
    s=SVG()
    # column 1
    s.group(50,90,430,560,'① 节点抽取',COL['blue'],fill=COL['blueBg'])
    s.card(85,150,360,120,'界面源码','组件、标签与可见文本',COL['blue'],'doc',fill='#fff',tsize=24,ssize=17)
    s.line(265,270,265,330,COL['gray'],3)
    nodes=[('可见文本','“提交订单”'),('测试标识','cart-add'),('角色','button'),('无障碍标签','提交')]
    for i,(k,v) in enumerate(nodes):
        y=330+i*72
        s.card(85,y,360,56,k,v,COL['blue'],'search',fill='#fff',tsize=19,ssize=16)
    # column 2
    s.group(520,90,440,560,'② 两轮匹配',COL['purple'],fill=COL['purpleBg'])
    s.card(555,160,370,100,'第一轮：按节点键','键相同则视为同一节点',COL['purple'],'branch',fill='#fff',tsize=22,ssize=16)
    s.card(555,300,370,100,'第二轮：回退匹配','同标签且同测试标识/事件',COL['purple'],'search',fill='#fff',tsize=22,ssize=16)
    s.card(555,440,370,100,'两轮均未命中','旧节点删除，新节点新增',COL['orange'],'plus',fill='#fff',tsize=22,ssize=16)
    s.add('<path d="M484,356 L516,370 L484,384" stroke="#64748B" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    # column 3
    s.group(1000,90,550,560,'③ 变更分类',COL['green'],fill=COL['greenBg'])
    types=[('新增','新出现的界面节点',COL['green'],'plus'),('删除','不再存在的旧节点',COL['orange'],'wrench'),('修改','同一节点字段变化',COL['blue'],'gear')]
    for i,(t,sub,c,ic) in enumerate(types):
        y=150+i*135
        s.card(1035,y,480,105,t,sub,c,ic,fill='#fff',tsize=24,ssize=17)
    s.add('<path d="M964,356 L996,370 L964,384" stroke="#64748B" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    # example strip
    s.group(50,690,1500,220,'示例：从界面变更到节点级差异',COL['gray'],fill='#F8FAFC')
    s.card(90,750,440,120,'例 A：测试标识变化','cart-add → cart-add-btn',COL['blue'],'search',fill='#fff',tsize=22,ssize=17)
    s.card(580,750,440,120,'例 B：链接变化','reactjs.org → react.dev',COL['purple'],'branch',fill='#fff',tsize=22,ssize=17)
    s.card(1070,750,440,120,'例 C：文案变化','Red → Crimson',COL['orange'],'doc',fill='#fff',tsize=22,ssize=17)
    s.save('fig3_4_uidiff.svg')

for fn in [fig21,fig31,fig32,fig33,fig34]:
    fn()
print('done')
