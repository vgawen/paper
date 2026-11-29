# -*- coding: utf-8 -*-
import json, os, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

OUT='docs/图片样张/生成图/charts'
os.makedirs(OUT,exist_ok=True)
plt.rcParams.update({
    'font.family':'serif',
    'font.serif':['Songti SC','SimSong','Times New Roman'],
    'axes.unicode_minus':False,
    'font.size':9,
    'axes.labelsize':9,
    'axes.titlesize':10,
    'xtick.labelsize':8,
    'ytick.labelsize':8,
    'legend.fontsize':8,
    'axes.spines.top':False,
    'axes.spines.right':False,
    'grid.color':'#CBD5E1',
    'grid.alpha':0.35,
    'grid.linestyle':'--',
    'grid.linewidth':0.6,
    'figure.dpi':300,
    'savefig.dpi':300,
    'savefig.bbox':'tight',
})
C={'blue':'#2563EB','blueL':'#93C5FD','green':'#059669','greenL':'#6EE7B7',
   'orange':'#D97706','orangeL':'#FCD34D','purple':'#7C3AED','gray':'#64748B','light':'#E2E8F0'}
BASE='diffe2e/experiments/out'

def load_json(p): return json.load(open(p,encoding='utf-8'))
def load_jsonl(p): return [json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=300,bbox_inches='tight',facecolor='white')
    plt.close(fig)

# ---------- 5-1 equivalence ----------
def fig51():
    sets=[
        ('受控主体（24）', load_jsonl(BASE+'/rq1_dataset.jsonl')),
        ('tldraw（12）', load_jsonl(BASE+'/real/tldraw_examples_rq1.jsonl')),
        ('actual-budget（9）', load_jsonl(BASE+'/real/actual_desktop_rq1.jsonl')),
        ('mermaid（5）', load_jsonl(BASE+'/real/mermaid_live_rq1.jsonl')),
    ]
    fig,axes=plt.subplots(2,2,figsize=(6.3,4.2))
    for ax,(title,rows) in zip(axes.ravel(),sets):
        n=len(rows)
        x=np.arange(1,n+1)
        full=[r['metrics']['dual']['full_suite'] for r in rows]
        cov=[r['metrics']['coverage_only']['selected_count'] for r in rows]
        dual=[r['metrics']['dual']['selected_count'] for r in rows]
        ax.bar(x,full,color=C['light'],width=0.72,label='全量用例',zorder=1)
        ax.plot(x,cov,color=C['blue'],lw=1.4,marker='o',ms=2.6,label='覆盖基线',zorder=3)
        ax.scatter(x,dual,facecolors='none',edgecolors=C['orange'],s=18,lw=0.8,label='双信号方法',zorder=4)
        ax.set_title(title,pad=4)
        ax.set_xlim(0.3,n+0.7)
        ax.set_ylim(0,max(full)*1.18)
        ax.grid(axis='y')
        ax.set_xlabel('过渡序号')
        ax.set_ylabel('用例数')
    h,l=axes[0,0].get_legend_handles_labels()
    fig.legend(h,l,loc='upper center',ncol=3,frameon=False,bbox_to_anchor=(0.5,1.03))
    fig.text(0.5,0.005,'50 个过渡上两臂选中集合完全重合',ha='center',fontsize=8,color=C['gray'])
    fig.tight_layout(rect=[0,0.02,1,0.97])
    save(fig,'rq1_equiv50.png')

# ---------- 5-2 real transitions ----------
def fig52():
    sets=[('actual-budget（9 个过渡）',BASE+'/real/actual_desktop_rq1.jsonl'),
          ('mermaid-live-editor（5 个过渡）',BASE+'/real/mermaid_live_rq1.jsonl')]
    fig,axes=plt.subplots(1,2,figsize=(6.3,3.0))
    for ax,(title,p) in zip(axes,sets):
        rows=load_jsonl(p); n=len(rows); x=np.arange(1,n+1)
        full=[r['metrics']['dual']['full_suite'] for r in rows]
        sel=[r['metrics']['dual']['selected_count'] for r in rows]
        ax.bar(x,full,color=C['light'],width=0.72,label='全量用例')
        ax.bar(x,sel,color=C['blue'],width=0.42,label='选中用例')
        ax.set_title(title,pad=4)
        ax.set_xlabel('过渡序号'); ax.set_ylabel('用例数')
        ax.set_xlim(0.3,n+0.7); ax.set_ylim(0,max(full)*1.2)
        ax.grid(axis='y')
        ax.text(0.03,0.95,'召回率均为 1.0',transform=ax.transAxes,fontsize=8,color=C['gray'],va='top')
    h,l=axes[0].get_legend_handles_labels()
    fig.legend(h,l,loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(0.5,1.02))
    fig.tight_layout(rect=[0,0,1,0.95])
    save(fig,'rq1_real_transitions.png')

# ---------- 5-3 RQ2 scopes ----------
def fig53():
    n3=load_json(BASE+'/rq2_results.json')['summary']
    n8=load_json(BASE+'/new5_v2_20261108/rq2_new5_v2_results.json')['summary']['v2']
    n10=load_json(BASE+'/new10_20261108/rq2_new10_combined.json')['summary']
    metrics=[('execRate','可执行'),('relRate','变更相关'),('mutKillMean','变异杀伤'),('changeSensRate','版本敏感'),('semanticAutoRate','自动有效')]
    scopes=[('主实验（3 个缺口）',n3),('扩样一（8 个缺口）',n8),('扩样二（10 个缺口）',n10)]
    fig,axes=plt.subplots(1,3,figsize=(6.3,2.9),sharey=True)
    idx=np.arange(len(metrics)); w=0.36
    for ax,(title,summ) in zip(axes,scopes):
        d=[summ['diff'][k] for k,_ in metrics]; nd=[summ['nodiff'][k] for k,_ in metrics]
        ax.bar(idx-w/2,d,w,color=C['blue'],label='变更约束')
        ax.bar(idx+w/2,nd,w,color=C['orangeL'],edgecolor=C['orange'],lw=0.5,label='无约束')
        ax.set_xticks(idx); ax.set_xticklabels([l for _,l in metrics],rotation=25,ha='right')
        ax.set_ylim(0,1.08); ax.set_title(title,pad=4); ax.grid(axis='y')
        ax.set_ylabel('比例')
        for xx,a,b in zip(idx,d,nd):
            if b<0.01: ax.text(xx+w/2,0.02,'0',ha='center',va='bottom',fontsize=6,color=C['orange'])
    h,l=axes[0].get_legend_handles_labels()
    fig.legend(h,l,loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(0.5,1.02))
    fig.tight_layout(rect=[0,0,1,0.95])
    save(fig,'rq2_three_scopes.png')

# ---------- 5-4 gap matrix ----------
def fig54():
    d=load_json(BASE+'/new10_20261108/rq2_new10_combined.json')
    classes=['testid','text','attribute','structure','logic']
    labels=['测试标识','文本','属性','结构','逻辑']
    gaps=[g['gap_id'] for g in d['gaps']]
    M=np.full((len(gaps),len(classes)),np.nan); ann=[['' for _ in classes] for _ in gaps]
    for i,g in enumerate(d['gaps']):
        bc=g['arms']['diff'].get('by_class',{})
        for j,c in enumerate(classes):
            v=bc.get(c)
            if v and v.get('injected',0)>0:
                M[i,j]=v['killed']/v['injected']
                ann[i][j]=f"{v['killed']}/{v['injected']}"
    cmap=matplotlib.colors.LinearSegmentedColormap.from_list('kill',['#FEE2E2','#FDE68A','#86EFAC','#059669'])
    cmap.set_bad('#F1F5F9')
    fig,ax=plt.subplots(figsize=(6.0,4.0))
    im=ax.imshow(np.ma.masked_invalid(M),cmap=cmap,vmin=0,vmax=1,aspect='auto')
    ax.set_xticks(range(len(classes))); ax.set_xticklabels(labels)
    ax.set_yticks(range(len(gaps))); ax.set_yticklabels(gaps)
    ax.set_xlabel('变异算子类别'); ax.set_ylabel('缺口')
    for i in range(len(gaps)):
        for j in range(len(classes)):
            if ann[i][j]: ax.text(j,i,ann[i][j],ha='center',va='center',fontsize=7,color='#0F172A')
    cb=fig.colorbar(im,ax=ax,fraction=0.035,pad=0.02); cb.set_label('杀伤率')
    ax.set_xticks(np.arange(-.5,len(classes),1),minor=True); ax.set_yticks(np.arange(-.5,len(gaps),1),minor=True)
    ax.grid(which='minor',color='white',lw=1.2); ax.tick_params(which='minor',length=0)
    fig.tight_layout()
    save(fig,'rq2_gap_operator_matrix.png')

# ---------- 5-5 evidence ladder ----------
def fig55():
    stages=[('全部断裂',9604),('语义锚点可达',1172),('改写器评估',578),('无泄漏端到端',414),('模型修复',30),('规则修复',14)]
    labels=[s[0] for s in stages]; vals=[s[1] for s in stages]
    fig,ax=plt.subplots(figsize=(6.2,3.2))
    colors=['#94A3B8','#60A5FA','#3B82F6','#2563EB','#F59E0B','#D97706']
    bars=ax.barh(range(len(vals))[::-1],vals,color=colors,height=0.62)
    ax.set_yticks(range(len(vals))[::-1]); ax.set_yticklabels(labels)
    ax.set_xscale('log'); ax.set_xlim(8,12000)
    ax.set_xlabel('样本数（对数轴）'); ax.grid(axis='x')
    for b,v in zip(bars,vals):
        pct=v/9604*100
        ax.text(v*1.12,b.get_y()+b.get_height()/2,f'{v:,}（{pct:.1f}%）',va='center',fontsize=7.5)
    fig.tight_layout()
    save(fig,'rq3_evidence_ladder.png')

# ---------- 5-6 per repo ----------
def fig56():
    d=load_json('diffe2e/realproj/results/reprobreak_e2e.json')
    rows=d['rows']; repos=['ghiscoding/angular-slickgrid','tryghost/koenig','nasa/openmct','microsoft/playwright']
    short=['Angular-Slickgrid','Koenig','OpenMCT','Playwright']
    pool=[sum(1 for r in rows if r['repo']==rp) for rp in repos]
    rule=[sum(1 for r in rows if r['repo']==rp and r.get('rule')) for rp in repos]
    llm=[sum(1 for r in rows if r['repo']==rp and r.get('llm')) for rp in repos]
    fig,axes=plt.subplots(1,2,figsize=(6.3,3.0))
    y=np.arange(len(repos))
    axes[0].barh(y,pool,color=C['blueL'],edgecolor=C['blue'],height=0.6)
    axes[0].set_yticks(y); axes[0].set_yticklabels(short); axes[0].invert_yaxis()
    axes[0].set_xlabel('评估池样本数'); axes[0].set_title('（a）各项目池量',pad=4)
    for i,v in enumerate(pool): axes[0].text(v+3,i,str(v),va='center',fontsize=7.5)
    axes[0].set_xlim(0,max(pool)*1.18); axes[0].grid(axis='x')
    h=0.34
    axes[1].barh(y-h/2,rule,h,color=C['blue'],label='规则修复')
    axes[1].barh(y+h/2,llm,h,color=C['orange'],label='模型修复')
    axes[1].set_yticks(y); axes[1].set_yticklabels([]); axes[1].invert_yaxis()
    axes[1].set_xlabel('修复成功数'); axes[1].set_title('（b）各项目修复命中',pad=4)
    h,l=axes[1].get_legend_handles_labels()
    fig.legend(h,l,loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(0.5,1.02))
    fig.tight_layout(rect=[0,0,1,0.95])
    save(fig,'rq3_per_repo_minority.png')

# ---------- 5-7 protocol distribution ----------
def fig57():
    cats=['结构性过时','期望变化','疑似回归']
    main=[40,0,0]; exp=[39,1,0]
    fig,ax=plt.subplots(figsize=(6.2,2.4))
    y=[1,0]
    left=np.zeros(2)
    colors=[C['blue'],C['orange'],C['gray']]
    for c,col in zip(range(3),colors):
        vals=np.array([main[c],exp[c]])
        ax.barh(y,vals,left=left,color=col,height=0.5,label=cats[c])
        for yy,v,l in zip(y,vals,left):
            if v>0: ax.text(l+v/2,yy,str(v),ha='center',va='center',fontsize=8,color='white' if col!=C['gray'] else '#0F172A')
        left+=vals
    ax.set_yticks(y); ax.set_yticklabels(['主批（40 条）','独立扩展批（40 条）'])
    ax.set_xlim(0,40); ax.set_xlabel('样本数')
    ax.legend(frameon=False,ncol=3,loc='upper center',bbox_to_anchor=(0.5,1.25))
    ax.grid(axis='x')
    fig.tight_layout()
    save(fig,'rq3_protocolb_distribution.png')

# ---------- 5-8 RQ4 ----------
def fig58():
    d=load_json(BASE+'/real/actual_desktop_rq4_batch.json')
    rows=d['transitions_detail']
    fig,axes=plt.subplots(1,2,figsize=(6.3,3.2),gridspec_kw={'width_ratios':[1.25,1]})
    ax=axes[0]
    x=np.arange(1,len(rows)+1)
    vals=[r['selected_count'] for r in rows]
    cols=[C['green'] if r['bucket']=='empty' else C['light'] for r in rows]
    ax.bar(x,vals,color=cols,edgecolor=C['gray'],lw=0.5,width=0.7)
    ax.set_xticks(x); ax.set_xticklabels([str(i) for i in x])
    ax.set_xlabel('过渡序号'); ax.set_ylabel('选中用例数'); ax.set_ylim(0,38); ax.grid(axis='y')
    ax.set_title('（a）逐过渡选中用例数',pad=4)
    ax.text(0.98,0.98,'均值净收益 0.111，中位数 0\n1 个空选集，8 个全选集',transform=ax.transAxes,ha='right',va='top',fontsize=7.5,color=C['gray'],bbox=dict(facecolor='white',edgecolor='none',alpha=0.85))
    ax.text(3,3,'空选集（0）',ha='center',va='bottom',fontsize=7,color=C['green'])
    # cost
    ax=axes[1]
    cost=load_json(BASE+'/llm_cost.json')
    items=[('生成实验','rq2'),('受控修复','rq3_controlled'),('真实修复','reprobreak_e2e'),('合计','total')]
    labels=[a for a,_ in items]; vals=[cost['by_experiment'][k]['estimated_usd'] if k!='total' else cost['total']['estimated_usd'] for _,k in items]
    colors=[C['blueL'],C['blue'],C['orange'],C['gray']]
    ax.barh(range(len(vals))[::-1],vals,color=colors,height=0.6)
    ax.set_yticks(range(len(vals))[::-1]); ax.set_yticklabels(labels)
    ax.set_xscale('log'); ax.set_xlabel('估算成本（美元，对数轴）'); ax.grid(axis='x')
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v,p: f'{v:g}'))
    ax.xaxis.set_minor_formatter(FuncFormatter(lambda v,p: ''))
    for i,(y,v) in enumerate(zip(range(len(vals))[::-1],vals)):
        ax.text(v*1.15,y,f'{v:.3f}',va='center',fontsize=7.5)
    ax.set_title('（b）模型调用成本',pad=4)
    fig.tight_layout()
    save(fig,'rq4_net_saving.png')

for fn in [fig51,fig52,fig53,fig54,fig55,fig56,fig57,fig58]:
    fn()
print('done')
