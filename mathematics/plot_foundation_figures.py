"""Reproduce foundation curves; requires numpy and matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "assets" / "reproduced"
OUT.mkdir(exist_ok=True)
def save(name, xlabel, ylabel):
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(alpha=.25)
    plt.tight_layout()
    plt.savefig(OUT / (name + ".svg"))
    plt.close()

n = np.arange(9)
plt.plot(n,100+20*n,"o-",label="+20")
plt.plot(n,100*1.2**n,"o--",label="×1.2")
plt.legend()
save("foundation-growth","Step n","Amount")
x = np.linspace(-3,3,601)
for name,base in [("exp2",2),("exp-half",.5)]:
    plt.plot(x,base**x)
    plt.scatter(np.arange(-3,4),base**np.arange(-3,4,dtype=float))
    save("foundation-"+name,"Exponent x","Output")
for name,base in [("log2",2),("log-half",.5),("log10",10),("ln",np.e)]:
    x=np.linspace(.0001,12 if base==10 else 8,10001)
    plt.plot(x,np.log(x)/np.log(base))
    plt.scatter([1,base],[0,1])
    plt.ylim((-2,1.3) if base==10 else (-3.5,5 if base==.5 else 3.5))
    save("foundation-"+name,"Argument x","Exponent")
x=np.linspace(.5,4,601)
plt.plot(x,1/x)
t=np.linspace(1,np.e,601)
plt.fill_between(t,0,1/t,alpha=.3)
save("foundation-ln-area","t","1/t")
