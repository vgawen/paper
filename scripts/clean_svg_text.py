# -*- coding: utf-8 -*-
import re,glob,os
src='diffe2e/experiments/out/figs'; out='build/figs_clean'
os.makedirs(out,exist_ok=True)
bad=re.compile(r'§|out/|\.json|\.mjs|数据：|原始值|结构示意|正文未定义|三段分区|仅评估|不参与|禁止|注：|说明：|字段|代码例|变量名|图示|箭头|加粗|斜纹|空心|实心|示意，无实验数字|符号均已在|修复输入仅限|new_locator|prompt|DOM/trace|outcome|status, fingerprint|经验真值|仅供评估|Safety–Reduction 对比|逐例选中集合等价|证据阶梯|样本构造决定|provider usage|不合并|不以均值掩盖|不按池比例|未测量|可能偏乐观|不合并、不求和|killed/injected|by_class|gaps\[\]|arms\.')
reps=[
('旧版本（旧版本）','旧版本'),('新版本（新版本）','新版本'),
('UI 臂','界面信号臂'),('ui 臂','界面信号臂'),('targeted E2E set','目标 E2E 测试集'),
('评估用 评估基准 另计','评估基准另计'),
('spec 文件','测试文件'),('cart.spec.ts','购物车测试'),('src/cart.js','购物车模块'),
('changedEntities(代码变更)','变更实体集'),('T_touch = ∪ 反向索引[e]','触达测试集 = 反向索引并集'),
('M_old','旧映射'),('MODIFY','修改'),('ADD','新增'),('REMOVE','删除'),
('data-testid','测试标识'),('testId','测试标识'),('testID','测试标识'),('onClick','点击事件'),('onSubmit','提交事件'),
('href','链接'),('tag','标签'),('key','键'),('locator','定位器'),('changes: 链接','变化字段：链接'),
('dynamic（插桩证据）','动态边（插桩证据）'),('ui（定位器/文本证据）','界面边（定位器/文本证据）'),
('复用自 旧映射','复用自旧映射'),('本次更新：changed_files','本次更新：变更文件数'),
('full_suite','全量套件'),('UI 信号','界面信号'),
('{kind, 键}','{类型, 锚值}'),('kind','类型'),('text','文本'),('role','角色'),('aria','无障碍标签'),('handler','事件处理器'),
('name/title/placeholder','名称/标题/占位提示'),
('cart 页面组件','购物车页面组件'),('c08 一次过渡','一次过渡'),
('例 A｜c08：','例 A：'),('例 B｜C1：','例 B：'),('例 C｜C1：','例 C：'),
('T_touch','触达测试集'),('changedFiles','变更文件'),('M_new','新映射'),('UI 边','界面边'),
('button','按钮'),('text: "Red"','文本："Red"'),('text: "Crimson"','文本："Crimson"'),
('a:text:Learn React','链接文本：Learn React'),('a:text','链接文本'),
('V_old','旧版本'),('V_new','新版本'),('Semantic UI Diff','语义界面差分'),('targeted set','目标测试集'),
('oracle','评估基准'),('A_obs','经验受影响集'),('A*','真正受影响集'),
('SelCov','覆盖臂'),('SelUI','界面信号臂'),('Sel','选择集'),
('coverage_only','覆盖基线'),('uidiff_only','界面信号基线'),('dual','双信号方法'),('ours','本文方法'),
('entityIndex','反向索引'),('diff','代码变更'),('S=','召回率='),('P=','精确率='),('R=','缩减率='),
('n=','样本数='),('full','全选集'),('empty','空选集'),
('Reduction（用例缩减比例）','用例缩减率'),('Safety（召回率）','召回率'),
('retest_all','全量重测'),('random_k','随机选取'),('static_heuristic','静态启发式'),
('actual_desktop','真实桌面场景'),('NetSaving','净收益率'),('mean=','均值='),('median=','中位数='),('break-even=','盈亏平衡='),
('rq3_controlled','受控修复'),('reprobreak_e2e','真实修复'),('rq2','生成实验'),('LLM 非时间成本','模型调用非时间成本'),('估算成本（USD）','估算成本（美元）'),('选中=f全量','选中=全量'),
]
for f in sorted(glob.glob(src+'/*.svg')):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'viewBox="([^"]+)"',s); h=float(m.group(1).split()[3]) if m else 0
    def fix(m):
        t=m.group(0)
        mo=re.match(r'(<text\b[^>]*>)(.*?)(</text>)',t,re.S)
        if not mo: return t
        open_tag,inner,close=mo.groups()
        content=re.sub(r'<[^>]+>','',inner).strip()
        if bad.search(content): return ''
        y=re.search(r'\by="([\d.]+)"',open_tag)
        if y and h and float(y.group(1))>0.83*h and len(content)>12: return ''
        for a,b in reps: inner=inner.replace(a,b)
        return open_tag+inner+close
    s=re.sub(r'<text\b.*?</text>',fix,s,flags=re.S)
    # commit hash labels
    for i,hh in enumerate(['abb1e4f','8f2302e','1279e7c','81ea158','674c6f1','fbdad57','a492453','9cd5ed4','19cea1a'],1):
        s=s.replace(hh+' · ','过渡 %d · '%i)
    open(os.path.join(out,os.path.basename(f)),'w',encoding='utf-8').write(s)
print('done')
