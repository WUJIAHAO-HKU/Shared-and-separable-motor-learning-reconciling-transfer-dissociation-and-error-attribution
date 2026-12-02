from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
import numpy as np,json,subprocess,imageio_ffmpeg,math
w=Path(__file__).resolve().parent
d=w.parent/'figure_sources'/'data'
z=np.load(d/'crossstudy_predictions.npz')
ex=np.array(json.loads((d/'counterexamples.json').read_text())['B'])[:,:,0]
cm=np.array(json.loads((d/'recovery.json').read_text())['confusion'])
bg='#F8F7F3'; ink='#132F3B'; muted='#48636B'; sea='#076E72'; rust='#AC4929'; rule='#C6D2CD';white='#FFFFFF'
@lru_cache(None)
def f(n,kind):return ImageFont.truetype('C:/Windows/Fonts/'+{'s':'segoeui.ttf','b':'segoeuib.ttf','t':'georgia.ttf'}[kind],n)
def txt(draw,x,y,text,n=24,color=ink,kind='s'):
 assert text.isascii(),text
 size=f(n,kind)
 assert x+size.getlength(text)<=1272,(text,x+size.getlength(text))
 draw.text((x,y),text,font=size,fill=color,anchor='lt')
def page(k,title,sub):
 im=Image.new('RGB',(1280,720),bg);g=ImageDraw.Draw(im)
 txt(g,68,42,'SHARED AND SEPARABLE MOTOR LEARNING',17,sea,'b')
 txt(g,986,42,'SUPPLEMENTARY MOVIE 1',16,muted)
 g.line((68,80,1210,80),fill=rule,width=2)
 txt(g,66,105,title,43,ink,'t');txt(g,69,183,sub,23,muted)
 return im,g
def plot(g,x,y,width,height,lo,hi,ticks,xlast,xticks,series,maxindex,points=False,color=sea):
 def point(k,v):return(x+k*width/xlast,y+height*(hi-v)/(hi-lo))
 for v in ticks:
  _,yy=point(0,v);g.line((x,yy,x+width,yy),fill=rule,width=1);txt(g,x-47,yy-8,f'{v:g}',16,muted)
 for ix,tag in xticks:
  xx,_=point(ix,0);g.line((xx,y+height,xx,y+height+7),fill=muted);txt(g,xx-8,y+height+12,tag,16,muted)
 g.line((x,y,x,y+height,x+width,y+height),fill=muted,width=2)
 N=min(len(series),max(0,int(maxindex)));coords=[point(k,v) for k,v in enumerate(series[:N])]
 if points:
  for xx,yy in coords:g.ellipse((xx-4,yy-4,xx+4,yy+4),fill=color)
 elif N>=2:g.line(coords,fill=color,width=4,joint='curve')
def draw(k,t):
 if k==0:
  im,g=page(k,'Two forces during a reach','A robot pushes the hand sideways. What changes with practice?')
  for x,label,col in [(110,'Anticipatory compensation',sea),(690,'Correction after a cursor jump',rust)]:
   txt(g,x,287,label,29,col,'b');cx=x+220;g.line((cx,374,cx,468),fill=rule,width=2)
   g.ellipse((cx-11,360,cx+11,382),outline=sea,width=3)
   if x<500:
    g.line((cx-22,397,cx-22,510),fill=muted,width=4);g.line((cx+22,397,cx+22,510),fill=muted,width=4)
   else:
    if t>2:g.ellipse((cx+67,437,cx+81,451),fill=rust)
   g.ellipse((cx-8,436,cx+8,452),fill=ink)
   length=int((105 if x<500 else 85)*min(1,max(0,(t-(.4 if x<500 else 2.7))/.8)))
   if length>12:
    g.line((cx,444,cx-length,444),fill=col,width=5);g.polygon([(cx-length-8,444),(cx-length+6,436),(cx-length+6,452)],fill=col)
  txt(g,108,540,'The hand presses against the channel wall.',23)
  txt(g,689,540,'Measure the extra force after the jump.',23)
  txt(g,69,652,'Task schematic. Visual feedback force was scored 180-230 ms after the jump.',20,muted)
 elif k==1:
  im,g=page(k,'Both forces fall. Their ratio rises.','Constructed example: the two responses share the same two decay rates.')
  for ix,(name,data,col) in enumerate([('Prepared force',ex[:,0],sea),('Corrective force',ex[:,1],rust)]):
   x=120+ix*605;txt(g,x,259,name+' (model units)',23,col,'b')
   plot(g,x,330,430,198,0,.4,[0,.2,.4],12,[(0,'0'),(4,'4'),(8,'8'),(12,'12')],data,2+13*min(t/6,1),color=col)
   txt(g,x+90,579,'Steps without new error',20,muted)
  txt(g,69,650,'Prepared / corrective force: 1.09 at step 0 and 1.37 at step 4. These are simulated values.',20,muted)
 elif k in (2,3,4,5):
  rev=k>=4;axis=k%2;src='visual_clamp' if rev else 'visual_errors';code=src+'_180_230_shared_two_mixed_source_cv_ridge'
  pred=z[code][0][:,axis];obs=z[code+'_target'][:,0].mean(axis=0)[:,axis]
  name='Corrective force change (N)' if axis else 'Compensation change (unitless)'
  im,g=page(k,'Predict one study from the other',('Fit: sideways error hidden.   Test: sideways error visible.' if rev else 'Fit: sideways error visible.   Test: sideways error hidden.'))
  txt(g,120,256,name,23,ink,'b');lo,hi=(-2,3.5) if axis else (-.2,1.2)
  # Draw the observations only after the frozen prediction has appeared.
  xx,yy,ww,hh=125,313,810,205
  plot(g,xx,yy,ww,hh,lo,hi,[-1,0,1,2,3] if axis else [0,.5,1],69,[(0,'1'),(34,'35'),(69,'70')],pred,2+69*min(1,t/2.5))
  if t>3:
   for i,val in enumerate(obs[:max(0,min(70,int((t-3)*26)))]):
    px=xx+i*ww/69;py=yy+hh*(hi-val)/(hi-lo);g.ellipse((px-4,py-4,px+4,py+4),fill=rust)
  g.line((975,354,1024,354),fill=sea,width=4);txt(g,975,375,'Frozen prediction',19,sea)
  if t>3:
   g.ellipse((991,437,1002,448),fill=rust);txt(g,975,467,'Human mean',19,rust)
  txt(g,424,573,'Practice block (12 trials)',20,muted)
  txt(g,69,650,'Abrupt exposure; 12 participants per study. Franklin & Franklin (2021, 2023).',20,muted)
 elif k==6:
  im,g=page(k,'Which prediction improved?','Allowing two rates of change improved prediction chiefly for anticipatory compensation.')
  for ix,(label,val,interval) in enumerate([('Visible to hidden','0.850','95% interval  0.472 to 1.296'),('Hidden to visible','0.459','95% interval  0.292 to 0.627')]):
   x=120+ix*605;txt(g,x,298,label,29,ink,'b');txt(g,x,372,val,74,sea,'t');txt(g,x,499,interval,23,muted)
  txt(g,69,635,'Values show the decrease in joint standardized mean squared error',20,muted)
  txt(g,69,665,'when moving from one to two common rates. Larger decreases indicate better prediction.',20,muted)
 elif k==7:
  im,g=page(k,'Can the model be identified from force alone?','Synthetic recovery: 20 new records per family, with noise sampled from human residuals.')
  for c,label in enumerate(['C1','S1','C2','S2']):txt(g,235+c*83,260,label,20,muted,'b');txt(g,145,326+c*62,label,20,muted,'b')
  for row in range(4):
   for col in range(4):
    n=int(cm[row,col]);x=211+col*83;y=309+row*62;g.rectangle((x,y,x+80,y+59),fill='#D5E8E5' if row!=col else '#8FCAC2',outline=rust if row>=2 and col>=2 and col!=row else bg,width=3);txt(g,x+26,y+17,str(n),25,ink,'b')
  txt(g,655,297,'41 of 80 labels recovered',33,sea,'b')
  for y,line in enumerate(['Rows show the generating model.','Columns show the selected model.','C: common rates. S: separate rates.','1 or 2: number of rates in each response.']):txt(g,655,372+42*y,line,21)
  txt(g,69,645,'Each two-rate family was mistaken for the other in 5 of its 20 records.',21,muted)
 else:
  im,g=page(k,'A new delay puts both accounts to the test','Proposed human experiment')
  for i,(label,detail) in enumerate([('Fit','Use matched practice and measure both forces at selected delays.'),('Predict','Freeze the models. Choose an unused delay where their predictions diverge.'),('Measure','At that delay, test each force on a separate first probe after matched practice.')]):
   y=273+i*82;txt(g,92,y,label,30,sea,'b');txt(g,275,y+3,detail,24)
  txt(g,69,558,'Human measurements: Franklin & Franklin, 2021 and 2023. Figshare 12816086 / 23271833 (CC BY 4.0).',18,muted)
  txt(g,69,597,'Model outputs and secondary analysis: JiaHao Wu, XinYan DING and Long Zeng.',19,muted)
  txt(g,69,647,'Tsinghua Shenzhen International Graduate School, Tsinghua University',20)
 return im
dur=[8,10,9,9,9,9,10,12,12]
if __name__=='__main__':
 out=w/'Force_Data.mov'
 proc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','4','-crf','18','-pix_fmt','yuv420p','-metadata:s:v:0','language=eng','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 try:
  for k,tmax in enumerate(dur):
   last=None;buf=None
   for i in range(tmax*30):
    t=i/30;key=i if t<([4,6.1,6,6,6,6,0,0,0][k]) else -1
    if key!=last:buf=draw(k,t).tobytes();last=key
    proc.stdin.write(buf)
 finally:proc.stdin.close()
 assert proc.wait()==0
