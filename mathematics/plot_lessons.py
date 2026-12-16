"""Run python mathematics/plot_lessons.py with NumPy and Matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'svg.hashsalt':'study-ai', 'font.size':12,
                     'axes.spines.top':False, 'axes.spines.right':False})
out=Path(__file__).parent/'assets'
blue,red='#1756ad','#b84413'
pi=np.pi

def save(fig,name):
    fig.savefig(out/('lesson-'+name+'.svg'),metadata={'Date':None},bbox_inches='tight')
    path = out / ("lesson-" + name + ".svg")
    path.write_text("".join(line.rstrip() + chr(10) for line in path.read_text().splitlines()))
    plt.close(fig)

def axes(ax):
    ax.grid(alpha=.18)
    ax.axhline(0,color='.45',lw=.8)
    ax.axvline(0,color='.45',lw=.8)

def ticks(ax):
    ax.set_xticks(np.arange(-2,3)*pi/2,['−π','−π/2','0','π/2','π'])
    ax.set_xlim(-pi,pi)
    ax.set_xlabel('Angle (rad)')

t=np.linspace(-pi,pi,801)
fig,rows=plt.subplots(3,2,figsize=(9,9),width_ratios=(1,2),layout='constrained')
for (circle,wave),theta,label in zip(rows,[pi/3,2*pi/3,-pi/3],['π/3','2π/3','−π/3']):
    for a in (circle,wave):
        axes(a)
    x,y=np.cos(theta),np.sin(theta)
    circle.set_aspect('equal')
    circle.plot(np.cos(t),np.sin(t),color='.55')
    circle.plot([0,x,x],[0,0,y],color=red,lw=2.5)
    circle.plot([0,x],[0,y],color=blue,lw=2)
    arc=np.linspace(0,theta,100)
    circle.plot(.52*np.cos(arc),.52*np.sin(arc),color=blue)
    circle.annotate('',xy=(.52*np.cos(theta),.52*np.sin(theta)),xytext=(.52*np.cos(.82*theta),.52*np.sin(.82*theta)),arrowprops=dict(arrowstyle='->',color=blue))
    circle.scatter(x,y,color=blue,zorder=4)
    circle.set(title='θ = '+label,xticks=[-1,0,1],yticks=[-1,0,1])
    ticks(wave)
    wave.plot(t,np.sin(t),color=blue,label='sin θ')
    wave.plot(t,np.cos(t),'--',color=red,label='cos θ')
    wave.axvline(theta,color='.3',ls=':')
    wave.scatter([theta]*2,[y,x],color=[blue,red],zorder=4)
    wave.set(ylim=(-1.2,1.2),yticks=[-1,0,1],title=f'sin θ = {y:.3f}     cos θ = {x:.3f}')
rows[0,1].legend(loc='upper left',ncol=2,fontsize=9)
save(fig,'circle-wave')

fig,rows=plt.subplots(4,2,figsize=(10,11),layout='constrained')
for ax,(label,v) in zip(rows.flat,[('2 cos x',2*np.cos(t)),('0.5 cos x',.5*np.cos(t)),('−cos x',-np.cos(t)),('cos(2x)',np.cos(2*t)),('cos(x/2)',np.cos(t/2)),('cos(x − π/2)',np.cos(t-pi/2)),('cos(x + π/2)',np.cos(t+pi/2)),('cos x + 1',np.cos(t)+1)]):
    axes(ax)
    ticks(ax)
    ax.plot(t,np.cos(t),color=blue)
    ax.plot(t,v,'--',color=red,lw=2)
    ax.set(ylim=(-2.25,2.25),yticks=[-2,0,2],title=label)
fig.suptitle('Solid: cos x     /     Dashed: transformed output')
save(fig,'cos')
fig,rows=plt.subplots(3,1,figsize=(8,8),layout='constrained')
for ax,(w,h,title) in zip(rows,[(1,0,'tan x'),(2,0,'tan(2x)'),(2,pi/4,'tan(2x − π/2)')]):
    axes(ax)
    ticks(ax)
    for k in range(-3,4):
        pole=h+(k+.5)*pi/w
        if -pi<=pole<=pi:
            ax.axvline(pole,color=red,ls='--')
        u=np.linspace(-np.arctan(5),np.arctan(5),300)
        ax.plot(h+(k*pi+u)/w,np.tan(u),color=blue,lw=2)
    ax.set(ylim=(-5,5),title=title,ylabel='Output')
save(fig,'tan')

fig,rows=plt.subplots(1,2,figsize=(9,3.8),layout='constrained')
for ax in rows:
    axes(ax)
x=np.linspace(-1,1,401)
rows[0].plot(x,np.exp(x),color=blue,label='exp(x)')
for n,style in [(1,'--'),(2,'-.'),(3,':')]:
    term=np.ones_like(x)
    s=term.copy()
    for j in range(1,n+1):
        term=term*x/j
        s+=term
    rows[0].plot(x,s,style,label=f'n={n}')
    rows[1].plot(x,np.abs(np.exp(x)-s),style,label=f'n={n}')
for ax,title in zip(rows,['Taylor polynomial at 0','Absolute error']):
    ax.set(xlabel='x',title=title)
    ax.legend(fontsize=9)
save(fig,'taylor')

fig,rows=plt.subplots(2,2,figsize=(9,6),layout='constrained')
for ax in rows.flat:
    axes(ax)
x=np.linspace(-.2,1.2,401)
rows[0,0].vlines([0,1],0,[.7,.3],color=blue,lw=3)
rows[0,0].scatter([0,1],[.7,.3],color=blue)
rows[0,0].set(title='Bernoulli: P(X = x)',ylim=(-.05,1.1),xlim=(-.2,1.2))
for i,(a,b,h) in enumerate([(-.2,0,0),(0,1,.7),(1,1.2,1)]):
    ax=rows[0,1]
    ax.plot([a,b],[h,h],color=blue,lw=2)
    if i!=2:
        ax.scatter(b,h,facecolor='white',edgecolor=blue,zorder=3)
    if i!=0:
        ax.scatter(a,h,color=blue,zorder=3)
ax.set(title='P(X ≤ x)',ylim=(-.05,1.1),xlim=(-.2,1.2))
a,b=rows[1]
a.plot([0,.5],[2,2],color=blue,lw=2)
a.hlines([0,0],[-.2,.5],[0,1.2],colors=blue,lw=2)
a.fill_between([.1,.3],0,2,color=blue,alpha=.25)
a.set(title='Uniform density on [0, 0.5]',ylim=(-.1,2.4),xlim=(-.2,1.2))
a.text(.55,1.1,'Area = 0.4')
b.plot(x,np.clip(2*x,0,1),color=blue,lw=2)
b.scatter([.1,.3],[.2,.6],color=red,zorder=4)
b.set(title='P(Y ≤ y)',ylim=(-.05,1.1),xlim=(-.2,1.2))
for ax in rows[0]: ax.set_xlabel('x')
for ax in rows[1]: ax.set_xlabel('y')
save(fig,'mass')

fig,rows=plt.subplots(1,2,figsize=(9,3.6),layout='constrained')
a,b=rows
t=np.linspace(0,1,601)
a.plot(t,3*np.cos(2*pi*t)+2*np.sin(4*pi*t),color=blue)
a.set(xlabel='Time (s)',ylabel='Signal',title='3 cos(2πt) + 2 sin(4πt)')
b.bar([-2,-1,1,2],[1,1.5,1.5,1],color=[red,blue,blue,red],width=.45)
b.set(xlabel='Frequency (Hz)',ylabel='Magnitude',title='Fourier coefficients |cₖ|',xticks=[-2,-1,0,1,2])
for ax in rows: axes(ax)
save(fig,'spectrum')

fig,rows=plt.subplots(1,2,figsize=(9,3.6),layout='constrained')
for a in rows: axes(a)
v=np.array([.7,.2,.1])
w=np.array([.4,.4,.2])
for i,(p,label) in enumerate([(v,'p'),(w,'q')]):
    rows[0].bar(np.arange(3)+.36*i-.18,p,width=.34,label=label,color=[blue,red][i],hatch=['','//'][i])
rows[0].legend()
rows[0].set(xticks=[0,1,2],xticklabels=['A','B','C'],ylabel='Probability')
h=-v@np.log(v)
kl=v@np.log(v/w)
rows[1].bar([0,1],[h,h],color=blue,label='H(p)')
rows[1].bar(1,kl,bottom=h,color=red,hatch='//',label='KL(p || q)')
rows[1].set(xticks=[0,1],xticklabels=['H(p)','H(p,q)'],ylabel='nat',ylim=(0,1.35),xlim=(-.6,1.6))
rows[1].legend(ncol=2,fontsize=9)
save(fig,'entropy')
