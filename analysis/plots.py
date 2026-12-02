"""Figure 3 draws frozen predictions and human observations from released arrays."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
R=Path(__file__).resolve().parent.parent
D=R/'analysis'
F=R/'figures'
F.mkdir(exist_ok=True)
B='#087598'; O='#BC572D'; K='#252D31'; P='#B2CAD3'; G='#637078'
colors=[B,O]
plt.rcParams.update({'font.family':['DejaVu Sans','Microsoft YaHei'],'axes.spines.top':False,'axes.spines.right':False,'font.size':9,'axes.linewidth':.7,'axes.edgecolor':K,'text.color':K,'axes.labelcolor':K,'xtick.color':K,'ytick.color':K,'xtick.major.width':.7,'ytick.major.width':.7,'pdf.fonttype':42,'savefig.facecolor':'white'})
pred=np.load(D/'crossstudy_predictions.npz')
prefix='visual_errors_180_230_'
obs=pred[prefix+'shared_two_mixed_source_cv_ridge_target'][:,0]
assert obs.shape==(12,70,2) and np.isfinite(obs).all()
scores=json.loads((D/'crossstudy_summary.json').read_text())['contrasts']
loc=json.loads((D/'localization_summary.json').read_text())['summary']
people=pd.read_csv(D/'localization_participants.csv')
def label(fig,x,y,letter,en,zh,cn):
 fig.text(x,y,letter,va='baseline',weight='bold',fontsize=15)
 fig.text(x+.035,y,zh if cn else en,va='baseline',weight='bold',fontsize=11.6)
def dots(ax,cn):
 t=lambda en,zh: zh if cn else en
 for i,row in enumerate(loc):
  group=people.loc[people.group==row['group'],'active_minus_passive'].to_numpy()
  assert len(group)==row['n'] and abs(group.mean()-row['means'][2])<1e-10
  # Spread points only horizontally. The deterministic order is independent of response.
  jitter=np.random.default_rng(791+i).permutation(np.linspace(-.23,.13,len(group)))
  ax.scatter(i+jitter,group,s=15,c=P,edgecolors='#557984',linewidths=.35,zorder=2)
  m=row['means'][2];lo,hi=row['ci95'][2]
  ax.errorbar(i+.24,m,yerr=[[m-lo],[hi-m]],fmt='D',ms=4.8,color=K,capsize=3,lw=1.5,zorder=3)
 ax.axhline(0,ls=(0,(3,3)),c='#858D91',lw=.8,zorder=0)
 ax.set(xticks=range(4),xticklabels=[t('Control','对照'),t('Instructed','指令'),t('Cursor jump','光标跳变'),t('Hand view','手部可见')],ylabel=t('Active − passive shift (°)','主动减被动定位偏移（°）'),xlim=(-.49,3.55),ylim=(-11,14),yticks=[-10,-5,0,5,10])
 ax.tick_params(axis='x',length=0)
def plot(cn=False):
 t=lambda en,zh: zh if cn else en
 fig=plt.figure(figsize=(9.2,6.6))
 a,b,c,d=[fig.add_axes(r) for r in [[.086,.60,.382,.265],[.592,.60,.379,.265],[.162,.115,.294,.268],[.594,.115,.377,.268]]]
 label(fig,.024,.964,'a','Prepared compensation','预期补偿',cn)
 label(fig,.527,.964,'b','Corrective force','纠正力',cn)
 label(fig,.024,.459,'c','Which model predicts better?','哪种模型预测得更准？',cn)
 label(fig,.527,.459,'d','Where was the hand?','参与者感到手在哪里？',cn)
 fig.text(.06,.915,t('Abrupt exposure · frozen predictions in the target study','突然暴露条件 · 目标研究中的冻结预测'),fontsize=9,color=G)
 for j,ax in enumerate([a,b]):
  x=np.arange(70); target=obs[:,:,j]
  ax.errorbar(x,target.mean(0),yerr=target.std(0,ddof=1)/np.sqrt(12),fmt='o',ms=2.6,color=K,ecolor='#A3ADB1',elinewidth=.6,capsize=0,zorder=2)
  for model,col,sty in [('shared_two_mixed',B,'-'),('separate_two',O,(0,(3.4,2.8)))]:
   ax.plot(x,pred[prefix+model+'_source_cv_ridge'][0,:,j],color=col,ls=sty,lw=1.6,zorder=3)
  ax.set(xlabel=t('Block (12 trials)','区块（每块12次试验）'),ylabel=[t('Compensation change','补偿指标变化'),t('Force change (N)','力的变化（N）')][j],xlim=(-1,70),xticks=[0,20,40,60])
  ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
 handles=[Line2D([],[],marker='o',ls='',mec=K,mfc=K,ms=4,label=t('Human mean ± SEM (n = 12)','人体均值 ± 标准误（n = 12）')),Line2D([],[],c=B,lw=1.7,label=t('Common rates','共用衰减率')),Line2D([],[],c=O,lw=1.7,ls=(0,(3.4,2.8)),label=t('Separate rates','各自衰减率'))]
 fig.legend(handles=handles,loc='center right',bbox_to_anchor=(.984,.923),ncol=3,columnspacing=1.05,handlelength=1.6,handletextpad=.45,fontsize=8.3,frameon=False)
 rows=[r for r in scores if r['window']=='180_230' and r['a']=='shared_two_mixed']
 for i,r in enumerate(rows):
  y=3-i;m=r['delta_b_minus_a'];lo,hi=r['ci95']
  c.errorbar(m,y,xerr=[[m-lo],[hi-m]],fmt='o',ms=5.7,mfc=K if i%2==0 else 'white',mec=K,ecolor=K,lw=1.15,capsize=3)
 c.axvline(0,ls=(0,(3,3)),c=G,lw=.8)
 c.set(ylim=(-.6,3.6),yticks=[3,2,1,0],yticklabels=[t('C → E   ridge','C → E  正则化'),t('unpenalized','无惩罚'),t('E → C   ridge','E → C  正则化'),t('unpenalized','无惩罚')],xticks=[-.08,-.04,0,.04],xlim=(-.082,.041),xlabel=t('MSE difference (separate − common)','均方误差差值（分别 − 共同）'))
 c.tick_params(axis='y',length=0,pad=6);c.spines['left'].set_visible(False)
 fig.text(.059,.414,t('C, visual clamp     E, visual errors','C，视觉钳制     E，视觉误差'),fontsize=8.7,color=G)
 # Angular localization task icon: two directions from the same hand-movement origin.
 icon=fig.add_axes([.863,.436,.118,.082]);icon.set(xlim=(-.08,1.1),ylim=(-.12,1.05));icon.axis('off')
 origin=(.12,.04)
 for end,col,ls in [((.29,.92),G,'-'),((.80,.75),B,(0,(2,2)))]:
  icon.plot([origin[0],end[0]],[origin[1],end[1]],color=col,ls=ls,lw=1.15)
  icon.plot(*end,marker='o',ms=3.1,mfc='white',mec=col,mew=1)
 angle=np.deg2rad(np.linspace(47,79,25))
 icon.plot(origin[0]+.36*np.cos(angle),origin[1]+.36*np.sin(angle),c=K,lw=1)
 icon.text(.46,.10,t('shift','偏移角'),fontsize=7.5,color=G)
 dots(d,cn)
 fig.text(.563,.414,t('One dot per person · diamonds show means and 95% CIs','每个点代表一人 · 菱形和线段为均值及95%区间'),fontsize=8.7,color=G)
 fig.savefig(F/('empirical_validation_zh.pdf' if cn else 'empirical_validation.pdf'))
 fig.savefig(F/('empirical_validation_zh.png' if cn else 'empirical_validation.png'),dpi=240);plt.close(fig)
plot();plot(True)


plt.rcdefaults()
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#193447','text.color':'#193447','axes.titleweight':'bold'})
colors=['#176e88','#d87552']
# Exact analytic counterexample, always labelled as constructed rather than human.
d=json.loads((D/'counterexamples.json').read_text());fig,axs=plt.subplots(1,2,figsize=(9,3.3),layout='constrained');k=d['delay'];rat=np.array(d['ratios'])
for j in range(2):axs[0].plot(k,rat[:,j],c=colors[j],lw=2,label=f'Input {j+1}')
axs[0].set(xlabel='Error-free retention steps',ylabel='Output 1 / output 2',title='Fixed readout, mixed temporal states');axs[0].legend(frameon=False)
cal=json.loads((D/'calibration_stress.json').read_text())['results'];rs=[r for r in cal if r['truth']=='mixture']
for key,c,lab in [('wrong_zero_loading_parameter_mse',colors[1],'Assume selective report'),('known_loading_parameter_mse',colors[0],'Known cross-loading')]:axs[1].plot([r['loading'] for r in rs],[r[key] for r in rs],'-o',c=c,label=lab)
axs[1].set(xlabel='Update loading in report',ylabel='Summed parameter squared error',title='Mixed input and update contrasts');axs[1].legend(frameon=False,fontsize=8)
fig.savefig(R/'figures/counterexamples.png',dpi=300);plt.close(fig)
print('Figures saved')
