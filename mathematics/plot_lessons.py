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
