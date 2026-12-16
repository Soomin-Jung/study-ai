"""Reproduce the mathematical functions used in the review figures.
Run with Python 3, numpy and matplotlib. Output is separate from checked-in SVGs;
plots reproduce numerical content, not necessarily identical layout.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "assets" / "reproduced"
OUT.mkdir(exist_ok=True)
def finish(name, xlabel, ylabel):
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(alpha=.25)
    plt.tight_layout()
    plt.savefig(OUT / (name + ".svg"))
    plt.close()

def curve(name, a, b, fn, xlabel, ylabel):
    x = np.linspace(a, b, 601)
    plt.plot(x, fn(x))
    finish(name, xlabel, ylabel)

curve("math-review-sin", -2*np.pi, 2*np.pi, np.sin, "Radians", "sin(x)")
curve("math-review-cos", -2*np.pi, 2*np.pi, np.cos, "Radians", "cos(x)")
curve("math-review-exponential-density", 0, 6, lambda x: np.exp(-x), "x", "Density")
def entropy(p):
    h = np.zeros_like(p)
    ok = (p > 0) & (p < 1)
    q = p[ok]
    h[ok] = -q*np.log(q)-(1-q)*np.log(1-q)
    return h
curve("math-review-entropy", 0, 1, entropy, "p", "Entropy (nat)")
t = np.linspace(0, 1, 601)
ts = np.arange(9)/8
plt.plot(t, np.cos(4*np.pi*t), label="2 Hz")
plt.plot(t, np.cos(20*np.pi*t), "--", label="10 Hz")
plt.scatter(ts, np.cos(4*np.pi*ts), label="8 Hz samples")
plt.legend()
finish("math-review-aliasing", "Time (s)", "Amplitude")
curve("math-review-decay", 0, 5, lambda t: np.exp(-t), "Time (s)", "x(t)")
s = np.linspace(0, 1, 601)
plt.plot(s, 1.5*s-.5*s**3, label="Cubic update")
plt.plot(s, s, "--", label="Identity")
plt.legend()
finish("math-review-newton-schulz", "s", "Next s")
a,b = np.meshgrid(np.linspace(-3,3,401),np.linspace(-2,2,401))
cs=plt.contour(a,b,a*a+3*b*b,levels=[1,2,4,7,9])
plt.clabel(cs)
finish("math-review-contour","a","b")
v=np.array([4.,2.,1.,.5])
plt.bar(np.arange(1,5),v)
for i,(value,energy) in enumerate(zip(v,np.cumsum(v*v)/np.sum(v*v)),1):
    plt.text(i,value,f"{energy:.1%}",ha="center")
finish("math-review-svd","Singular value index","Singular value")
t=np.arange(11)
plt.plot(t,2*.8**t,"o-")
finish("math-review-gd","Update step","w")
plt.plot([-5,0],[0,0],color="C0")
plt.plot([0,5],[1,1],color="C0")
plt.scatter([0],[0],facecolors="white",edgecolors="C0")
plt.scatter([0],[1],color="C0")
finish("activation-step","x","f(x)")
