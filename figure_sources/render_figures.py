from pathlib import Path
import json, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle
from PIL import Image
import pymupdf as pdf
S=Path(__file__).resolve().parent; O=S/'figures';D=S/'data';A=S/'art';O.mkdir(exist_ok=True)
read=lambda n:json.loads((D/(n+'.json')).read_text(encoding='utf8'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'savefig.facecolor':'white'})
def pic(f,n,box,loc):
 ax=f.add_axes(loc);ax.imshow(Image.open(A/f'{n}.png').crop(box));ax.axis('off');return ax
def save(f,n):
 f.savefig(O/f'Figure_{n}.pdf',dpi=290);plt.close(f)
def graph_area(f,loc):return f.add_axes(loc)
def static(n):
 im=Image.open(A/f'{n}.png');w,h=im.size
 d=pdf.open();p=d.new_page(width=w*.5,height=h*.5);p.insert_image(p.rect,filename=str(A/f'{n}.png'));d.save(O/f'Figure_{n}.pdf')
static(1)
# Keep the approved central apparatus; rebuild directional probe insets from the task.
f=plt.figure(figsize=(10.3,4.9));pic(f,2,(0,51,1110,847),[0,.02,.64,.96])
def inset(yp,force):
 ax=f.add_axes([.665,yp,.31,.30]);ax.set(xlim=(-1.6,1.6),ylim=(-.75,1.32),aspect='equal');ax.axis('off')
 ax.add_patch(Circle((0,1.1),.10,fc='white',ec='#4A8659',lw=1.6));ax.plot([0,0],[-.32,.93],'--',color='#ABB5B5',lw=1)
 if force:
  for x in [-.18,.18]:ax.plot([x,x],[-.59,.78],c='#87949B',lw=3)
  ax.annotate('',(-.95,-.18),(0,-.18),arrowprops=dict(arrowstyle='-|>',color='#14698E',lw=3))
 else:
  ax.annotate('',(-.66,.53),(0,.53),arrowprops=dict(arrowstyle='->',color='#C76020',lw=2));ax.plot(-.68,.53,'o',ms=6,mfc='white',mec='#C76020')
  ax.annotate('',(.93,-.18),(0,-.18),arrowprops=dict(arrowstyle='-|>',color='#794F88',lw=3))
 ax.plot(0,-.18,'o',ms=8,mfc='#DAE1E3',mec='#43545B')
inset(.57,True);inset(.10,False)
f.text(.665,.91,'b   Prepared force in a channel',weight='bold');f.text(.665,.466,'c   Correction after a cursor jump',weight='bold')
f.text(.69,.071,'Visual jump',color='#C76020',fontsize=9);f.text(.82,.071,'Hand response',color='#794F88',fontsize=9);f.text(.69,.022,'Feedback window   180–230 ms',fontsize=9);save(f,2)
c=read('counterexamples');k=np.array(c['delay']);H=np.array(c['H']);U=np.array(c['U']);p=np.array(c['poles']);amps=np.asarray(c['B'])[:,:,0];ratio=amps[:,0]/amps[:,1]
f=plt.figure(figsize=(10.3,4.4));f.text(.027,.94,'Constructed model',fontsize=12,weight='bold')
for j,(name,box,y) in enumerate([('Prepared force',(170,194,306,407),.57),('Corrective force',(174,572,303,771),.135)]):
 pic(f,3,box,[.022,y,.116,.31]);a=f.add_axes([.215,y,.33,.29]);components=H[j,:,None]*U[:,0,None]*(p[:,None]**k);assert np.allclose(components.sum(0),amps[:,j])
 a.stackplot(k,components,colors=['#3C8E80','#F2A047']);a.plot(k,amps[:,j],color='#342F32',lw=1.3);a.scatter(k[[0,4]],amps[[0,4],j],s=14,c='#342F32')
 a.set(ylim=(0,.40),xlim=(0,12),xticks=[0,4,8,12],yticks=[0,.2,.4],ylabel='Output (a.u.)');a.set_title(name,loc='left',fontsize=10.5)
 if j:a.set_xlabel('Error-free steps')
 else:a.tick_params(labelbottom=False)
b=f.add_axes([.685,.215,.28,.61]);b.plot(k,ratio,c='#793957',lw=2.3);b.set(xlim=(-.4,12.2),ylim=(1,1.68),xticks=[0,4,8,12],ylabel='Prepared / corrective',xlabel='Error-free steps')
for i in [0,4]:b.scatter(k[i],ratio[i],s=25,color='#793957');b.annotate(f'{ratio[i]:.2f}',(k[i],ratio[i]),xytext=(4,7),textcoords='offset points')
f.text(.48,.95,'■ Slow',color='#3C8E80');f.text(.58,.95,'■ Fast',color='#CD7718');save(f,3)
# Draw all heatmap cells and curves from the frozen predictions.
import plot_base
plot_base.D=D;plot_base.O=O;plot_base.out=lambda f,i:save(f,i);plot_base.fig4()
rec=read('recovery');mat=np.array(rec['confusion']);assert mat.sum()==80 and mat.trace()==41
f=plt.figure(figsize=(10,5.05))
picax=pic(f,5,(815,0,1752,490),[.494,.495,.497,.489])
# Exclude a fragment of the preview title in the corner of the illustration.
picax.add_patch(Polygon([(-.5,-.5),(101,-.5),(101,77),(-.5,77)],closed=True,fc='#FBF9F5',ec='none'))
f.text(.025,.923,'a   Synthetic recovery',fontsize=13,weight='bold')
a=f.add_axes([.095,.22,.34,.53]);a.imshow(mat,cmap='Blues',vmin=0,vmax=16,aspect='equal')
ids=['C1','S1','C2','S2'];a.set(xticks=range(4),yticks=range(4),xticklabels=ids,yticklabels=ids,xlabel='Recovered family',ylabel='Generating family')
for i in range(4):
 for j in range(4):a.text(j,i,str(mat[i,j]),ha='center',va='center',weight='bold',color='white' if mat[i,j]>9 else '#1F2832',fontsize=13)
for y,x in [(2,3),(3,2)]:a.add_patch(Rectangle((x-.5,y-.5),1,1,fill=False,ec='#E76B34',lw=2.0))
f.text(.045,.824,'20 synthetic instances per family',fontsize=9)
f.text(.035,.077,'C, common rates    S, separate rates\n1 or 2 temporal modes',fontsize=9)
f.text(.49,.451,'b   Held-out reaching behaviour',fontsize=11.5,weight='bold')
b=f.add_axes([.665,.13,.30,.26]);ds=read('crossstudy_summary')['contrasts']
for j,(src,var) in enumerate([(s,v) for s in ['visual_errors','visual_clamp'] for v in ['source_cv_ridge','unpenalized']]):
 r=next(r for r in ds if r['source']==src and r['variant']==var and r['window']=='180_230' and r['a']=='shared_two_mixed' and r['b']=='separate_two');m=r['delta_b_minus_a'];lo,hi=r['ci95'];b.errorbar(m,3-j,xerr=[[m-lo],[hi-m]],fmt='o',color=['#146A91','#815189'][j%2],capsize=3,lw=1.6)
b.axvline(0,c='#999',lw=.9);b.set(yticks=[3,2,1,0],yticklabels=['Errors → clamp · ridge','no penalty','Clamp → errors · ridge','no penalty'],xlabel='MSE difference (separate − common)',xlim=(-.082,.035));b.tick_params(labelsize=8);save(f,5)
f=plt.figure(figsize=(10,6.8))
# Retain the existing calibration inset in its original physical position.
base_x, base_w = .008, .984
strip_h = base_w * 10 / 6.8 * 473 / 1536
strip_y = .503 + (.486 - strip_h) / 2
split = 954 / 1536
pic(f,6,(954,57,1536,530),[base_x + base_w*split,strip_y,base_w*(1-split),strip_h])
scene = Image.open(A/'6_visibility_pair.png')
scene_ax = f.add_axes([base_x,strip_y,base_w*split,strip_h-.051])
scene_ax.imshow(scene)
scene_ax.axis('off')
for fraction, label in [(.25,'Hand occluded'),(.75,'Hand visible')]:
 f.text(base_x + base_w*split*fraction,strip_y+strip_h-.032,label,
        ha='center',va='center',weight='bold',fontsize=10)
a=f.add_axes([.11,.15,.80,.28]);people=pd.read_csv(D/'localization_participants.csv');s=read('localization_summary')
for i,r in enumerate(s['summary']):
 y=people.loc[people.group==r['group'],'active_minus_passive'].to_numpy();assert np.isclose(y.mean(),r['means'][2]) and len(y)==r['n']
 x=i+np.random.default_rng(i+332).permutation(np.linspace(-.18,.09,len(y)))
 a.scatter(x,y,s=17,fc='#8FBDC5',ec='#3E747F',lw=.38)
 m=y.mean();l,h=r['ci95'][2];a.errorbar(i+.18,m,yerr=[[m-l],[h-m]],fmt='D',color='#2B3335',capsize=3,lw=1.3,ms=4.5)
a.axhline(0,c='#777',lw=.8,ls=':');a.set(xticks=range(4),xticklabels=['Control (20)','Instructed (21)','Cursor jump (20)','Hand view (29)'],ylabel='Active − passive shift (°)',xlim=(-.46,3.48))
f.text(.11,.46,'One dot per participant     ◆ Group mean and 95% interval',fontsize=9)
contrast=s['contrast_handview_minus_control'];f.text(.18,.055,f"Hand view − control:   {contrast['mean']:.2f}°   [95% interval {contrast['ci95'][0]:.2f}°, {contrast['ci95'][1]:.2f}°]",fontsize=11)
save(f,6)

