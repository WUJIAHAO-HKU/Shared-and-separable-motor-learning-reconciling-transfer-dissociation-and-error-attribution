"""Redraw Figures 3–6 from the included analysis outputs. Run from any directory."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Arc
R=Path(__file__).resolve().parent; D=R/'data'; O=R.parent
load=lambda n:json.loads((D/(n+'.json')).read_text(encoding='utf8'))
B='#0A7190';V='#73538D';ORE='#BE5426';G='#657173';K='#20282B';GREEN='#34704F'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9.8,'axes.titlesize':11,'axes.labelsize':10,'axes.edgecolor':'#394245','axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'xtick.major.size':3,'ytick.major.size':3,'text.color':K,'axes.labelcolor':K,'pdf.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white'})
def out(fig,n):
 for ext in ['pdf','svg','png']:fig.savefig(O/f'Figure_{n}.{ext}',dpi=200)
 plt.close(fig)
def tag(fig,x,y,txt):fig.text(x,y,txt,fontsize=11.5,weight='bold',va='bottom')
def mini(ax,x,y,txt):ax.text(x,y,txt,transform=ax.transAxes,fontsize=9,color=G)
def fig3():
 data=load('counterexamples'); k=np.asarray(data['delay']);amp=np.asarray(data['B'])[:,:,0];ratio=amp[:,0]/amp[:,1]
 assert np.allclose(ratio,np.asarray(data['ratios'])[:,0])
 f=plt.figure(figsize=(8.3,3.85))
 a=f.add_axes([.092,.19,.439,.60]);b=f.add_axes([.65,.19,.30,.60])
 tag(f,.035,.885,'a   Decay of the two outputs');tag(f,.61,.885,'b   Prepared / corrective')
 for ax in [a,b]:
  ax.axvspan(-.25,.27,color='#F9E4CC',lw=0);ax.axvspan(3.72,4.28,color='#D8EBE1',lw=0);ax.set_xlim(-.3,12.5);ax.set_xticks([0,4,8,12]);ax.set_xlabel('Error-free steps')
 for j,c,label in [(0,B,'Prepared'),(1,V,'Corrective')]:
  a.plot(k,amp[:,j],c=c,lw=2.5,label=label);a.scatter(k[[0,4]],amp[[0,4],j],s=23,c=c,zorder=4)
 a.set(ylabel='Output (model units)',ylim=(0,.405));a.legend(frameon=False,loc='upper right',fontsize=9,handlelength=1.4)
 b.plot(k,ratio,c=K,lw=2)
 for loc,off,tx in [(0,(5,10),'1.09'),(4,(6,-18),'1.37')]:
  b.plot(loc,ratio[loc],'o',ms=5,c=K);b.annotate(tx,(loc,ratio[loc]),xytext=off,textcoords='offset points',weight='bold')
 b.set(ylabel='Output ratio',ylim=(.99,1.72),yticks=[1,1.2,1.4,1.6])
 f.text(.09,.825,'Constructed example   ·   retention factors 0.9 and 0.7',color=G,fontsize=9)
 out(f,3)
def fig4():
 pred=np.load(D/'crossstudy_predictions.npz')
 base='visual_errors_180_230_';ref=base+'shared_two_mixed_source_cv_ridge'
 obs=pred[ref+'_target'];assert obs.shape==(12,2,70,2)
 common=pred[ref]; sep=pred[base+'separate_two_source_cv_ridge'];k=np.arange(70)
 f=plt.figure(figsize=(10.2,5.15))
 tag(f,.018,.935,'a   Abrupt exposure');tag(f,.506,.935,'c   Individuals in the target study')
 tag(f,.018,.464,'b   Corrective force')
 for j,(yp,yl) in enumerate([(.555,'Compensation change'),(.134,'Force change (N)')]):
  a=f.add_axes([.081,yp,.375,.265]);tr=obs[:,0,:,j];m=tr.mean(0);se=tr.std(0,ddof=1)/np.sqrt(12)
  a.errorbar(k,m,yerr=se,fmt='.',ms=3,c=K,ecolor='#A1A9AC',elinewidth=.55,zorder=1)
  a.plot(k,common[0,:,j],c=B,lw=1.6);a.plot(k,sep[0,:,j],c=ORE,ls=(0,(3,2.2)),lw=1.4)
  a.set(xlim=(-.5,69.5),xticks=[0,20,40,60],ylabel=yl)
  if j:a.set_xlabel('Block (12 trials)')
  else:a.tick_params(labelbottom=False)
 f.text(.08,.865,'Target mean ± SEM, n = 12',fontsize=9,color=G)
 f.legend(handles=[Line2D([],[],c=B,lw=1.7,label='Common rates'),Line2D([],[],c=ORE,ls='--',label='Separate rates')],loc='lower left',bbox_to_anchor=(.066,-.008),ncol=2,frameon=False,fontsize=8.6,handlelength=1.7)
 for j,(xl,title,unit) in enumerate([(.56,'Compensation','unitless'),(.78,'Corrective force','N')]):
  vals=obs[:,:,:,j];lim=float(np.max(np.abs(vals))); norm=TwoSlopeNorm(vcenter=0,vmin=-lim,vmax=lim)
  for schedule,(yp,lab) in enumerate([(.585,'Abrupt'),(.33,'Gradual')]):
   a=f.add_axes([xl,yp,.185,.18]);im=a.imshow(vals[:,schedule],aspect='auto',origin='lower',cmap='PuOr_r',norm=norm,interpolation='nearest',extent=(-.5,69.5,.5,12.5))
   for cut in [9.5,59.5]:a.axvline(cut,c='white',lw=.55,ls=':')
   a.set(yticks=[1,12],xticks=[0,30,60])
   if not j:a.set_ylabel(lab,fontsize=9)
   if not schedule:a.set_title(title,fontsize=10);a.tick_params(labelbottom=False)
   else:a.set_xlabel('Block')
  cb=f.colorbar(im,cax=f.add_axes([xl,.158,.185,.019]),orientation='horizontal');cb.set_ticks([-lim,0,lim],labels=[f'−{lim:.1f}','0',f'{lim:.1f}']);cb.set_label(unit,fontsize=8.5,labelpad=0);cb.ax.tick_params(labelsize=8)
 f.text(.557,.858,'One row per participant; same row order in both schedules.',fontsize=8.5,color=G)
 f.text(.557,.045,'Model fits: visual-errors study   →   Test: visual-clamp study',fontsize=8.2,color=G)
 out(f,4)
def fig5():
 rec=load('recovery');C=np.asarray(rec['confusion']);assert C.sum()==80 and C.trace()==41
 labels=['Separate\n1 mode','Common\n1 mode','Common\n2 modes','Separate\n2 modes']
 order=[1,0,2,3];counts=C.diagonal()[order]
 f=plt.figure(figsize=(9.2,4.15));a=f.add_axes([.089,.24,.405,.53]);b=f.add_axes([.674,.24,.292,.53])
 tag(f,.023,.892,'a   Recovery with a known generator');tag(f,.545,.892,'b   Ranking in held-out humans')
 f.text(.089,.817,'20 synthetic instances per family',color=G,fontsize=9)
 a.bar(range(4),counts/20*100,width=.62,color=['#AED0D8','#AED0D8','#3E889A','#3E889A'],edgecolor='#24515D',lw=.75)
 a.axhline(25,ls=':',lw=1.3,c=K);a.text(3.56,27.7,'25%',fontsize=8.5,color=K,ha='right',bbox=dict(fc='white',ec='none',pad=0.6))
 for i,v in enumerate(counts):a.text(i,v*5+2.5,f'{v}/20',ha='center',fontsize=9,weight='bold')
 a.set(ylim=(0,100),yticks=[0,25,50,75,100],xticks=range(4),xticklabels=labels,ylabel='Correct family (%)')
 # Use the same two-mode architecture contrast in both studies and under both penalties.
 ds=[r for r in load('crossstudy_summary')['contrasts'] if r['window']=='180_230' and r['a']=='shared_two_mixed' and r['b']=='separate_two']
 for j,(src,var,lab) in enumerate([('visual_errors','source_cv_ridge','E → C   ridge'),('visual_errors','unpenalized','no penalty'),('visual_clamp','source_cv_ridge','C → E   ridge'),('visual_clamp','unpenalized','no penalty')]):
  r=next(r for r in ds if r['source']==src and r['variant']==var);m=r['delta_b_minus_a'];l,h=r['ci95'];y=3-j
  b.errorbar(m,y,xerr=[[m-l],[h-m]],fmt='o',mfc=K if j%2==0 else 'white',mec=K,color=K,capsize=2.5,lw=1.15)
 b.axvline(0,c=G,ls=':',lw=1);b.set(xlim=(-.085,.044),xticks=[-.08,-.04,0,.04],ylim=(-.6,3.6),yticks=[3,2,1,0],yticklabels=['E → C   ridge','no penalty','C → E   ridge','no penalty'],xlabel='MSE (separate − common)')
 b.tick_params(axis='y',length=0);b.spines['left'].set_visible(False)
 f.text(.592,.817,'180–230 ms feedback window',color=G,fontsize=9)
 f.text(.09,.065,'Abrupt fit → gradual test',color=G,fontsize=9)
 f.text(.568,.055,'E, visual errors     C, visual clamp',color=G,fontsize=9)
 out(f,5)
def fig6():
 d=pd.read_csv(D/'localization_participants.csv');s=load('localization_summary');groups=s['summary']
 f=plt.figure(figsize=(9,4.25))
 tag(f,.024,.9,'a   Two localization reports');tag(f,.426,.9,'b   Paired shifts in four groups')
 a=f.add_axes([.029,.19,.349,.60]);a.set_aspect('equal');a.axis('off');a.set(xlim=(-.2,3.55),ylim=(-.25,2.2))
 for i,(x,title,col) in enumerate([(.35,'Active',B),(2.20,'Robot-guided',V)]):
  origin=np.array([x,.33]);end=origin+np.array([.38,1.07]);rep=origin+np.array([.83,.82])
  if i:
   a.plot([x-.32,x-.15,end[0]],[.75,1.14,end[1]],lw=5,c='#B7C2C4',zorder=0)
   a.scatter([x-.32,x-.15],[.75,1.14],s=16,fc='white',ec=G,lw=.9)
  a.plot([origin[0],end[0]],[origin[1],end[1]],color=K,lw=1.9)
  a.plot([origin[0],rep[0]],[origin[1],rep[1]],color=col,ls='--',lw=1.8)
  a.scatter(*origin,s=32,fc=K,ec='white',lw=.7,zorder=4)
  a.scatter(*end,s=42,fc='white',ec=K,lw=1.3,zorder=3);a.scatter(*rep,s=25,fc=col,ec=col)
  a.add_patch(Arc(origin,.85,.85,theta1=45,theta2=70,color=col,lw=1.6))
  a.text(x+.23,1.70,title,ha='center',weight='bold',fontsize=10)
 a.text(1.57,-.06,'solid: hand     dashed: report',ha='center',fontsize=9,color=G)
 b=f.add_axes([.502,.28,.466,.49]);contrast=s['contrast_handview_minus_control']
 for i,r in enumerate(groups):
  sel=d[d.group==r['group']].sort_values('participant');y=sel.active_minus_passive.to_numpy()
  assert np.allclose(sel.active-sel.passive,y) and abs(y.mean()-r['means'][2])<1e-10
  off=np.random.default_rng(670+i).permutation(np.linspace(-.23,.11,len(y)))
  b.scatter(i+off,y,s=18,fc='#A9C7D0',ec='#4B777E',lw=.4)
  m=y.mean();l,h=r['ci95'][2];b.errorbar(i+.24,m,yerr=[[m-l],[h-m]],fmt='D',ms=4.5,c=K,capsize=2.8,lw=1.4)
 b.axhline(0,c=G,ls=':',lw=.8);b.set(ylabel='Active − passive shift (°)',xlim=(-.48,3.55),ylim=(-11,14),yticks=[-10,-5,0,5,10],xticks=range(4),xticklabels=['Control\n20','Instructed\n21','Cursor jump\n20','Hand view\n29']);b.tick_params(axis='x',length=0,labelsize=9)
 f.text(.505,.814,'Each dot: one person     ◆ mean and 95% interval',fontsize=8.9,color=G)
 f.text(.077,.106,'Hand view minus control',fontsize=10,weight='bold')
 f.text(.503,.103,f"{contrast['mean']:.2f}°   (95% interval {contrast['ci95'][0]:.2f}° to {contrast['ci95'][1]:.2f}°)",fontsize=10)
 out(f,6)
if __name__=='__main__':
 for fn in (fig3,fig4,fig5,fig6):fn()

