"""Rebuild the worked examples with python mathematics/plot_examples.py."""
from math import erf
import numpy as np
from plot_algebra import BLUE, RED, MINT, INK, panels, save


def single(name, title, x, y, xlabel="x", ylabel="f(x)"):
    fig, (ax,) = panels([title], width=6.7)
    ax.plot(x, y, color=BLUE)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    save(fig, name)


def functions():
    x = np.linspace(-5, 5, 801)
    sig = lambda u: 1/(1+np.exp(-u))
    cdf = (1+np.vectorize(erf)(x/np.sqrt(2)))/2
    for name, title, y in [
        ("relu", "ReLU", np.maximum(x, 0)),
        ("leaky-relu", r"Leaky ReLU  ($\alpha=0.1$)", np.maximum(x, .1*x)),
        ("elu", r"ELU  ($\alpha=1$)", np.where(x < 0, np.expm1(x), x)),
        ("gelu", r"GELU  $x\Phi(x)$", x*cdf),
        ("silu", r"SiLU  $x\sigma(x)$", x*sig(x)),
        ("sigmoid", r"Sigmoid  $\sigma(x)$", sig(x)),
        ("tanh", r"$\tanh(x)$", np.tanh(x)),
    ]:
        single("activation-"+name, title, x, y)

    for name, title, bounds, fn in [
        ("linear", "$2x+1$", (-3, 3), lambda x: 2*x+1),
        ("square", "$x^2$", (-3, 3), np.square),
        ("abs", "$|x|$", (-4, 4), np.abs),
        ("sigmoid", r"$1/(1+e^{-x})$", (-6, 6), sig),
        ("reciprocal", "$1/x$  ($x>0$)", (.2, 5), np.reciprocal),
    ]:
        t = np.linspace(*bounds, 601)
        single("primer-"+name, title, t, fn(t))
    t = np.linspace(-4, 4, 601)
    single("normal-density", "Standard normal density", t,
           np.exp(-t*t/2)/np.sqrt(2*np.pi), "z", r"$\varphi(z)$")
    single("optimization-loss", r"$L(w)=w^2/2$", t, t*t/2, "w", "L(w)")
    fig, (ax,) = panels(["Two classes"], width=7)
    for temp, color, style in zip([.5, 1, 2], [BLUE, RED, MINT], ["-", "--", ":"]):
        ax.plot(x, sig(x/temp), c=color, ls=style, label=f"T = {temp}")
    ax.set(xlabel="Logit difference", ylabel="Probability")
    ax.legend()
    save(fig, "softmax-temperature")
    fig, (ax,) = panels(["Growth"], width=7)
    n = np.arange(1, 11)
    for y, label, color in [(n, "n", BLUE), (n*n, "$n^2$", RED),
                            (1+np.log2(n), r"$1+\log_2 n$", MINT)]:
        ax.plot(n, y, marker="o", c=color, label=label)
    ax.set(xlabel="Input size  n", ylabel="Relative operations", xticks=n, xlim=(.7, 10.3))
    ax.legend()
    save(fig, "growth")


def geometry():
    fig, (ax,) = panels([""], width=5, height=4)
    ax.plot([0, 3, 3, 0], [0, 0, 4, 0], c=BLUE)
    ax.scatter(3, 4, color=RED, zorder=5)
    ax.text(3.2, 4, "(3, 4)")
    ax.text(1.5, .2, "3")
    ax.text(3.2, 2, "4")
    ax.text(.4, .95, "Length = 5", rotation=53.13)
    ax.set(aspect="equal", xlim=(-.3, 4.4), ylim=(-.3, 4.6))
    save(fig, "vector-length")
    fig, (ax,) = panels([""], width=5, height=4)
    ax.axis("off")
    ax.set(xlim=(-.6, 7.6), ylim=(-.6, 7.6), aspect="equal")
    ax.fill([0, 7, 7, 0], [0, 0, 7, 7], ec=INK, fc="#fff5e8", lw=2)
    ax.fill([3, 7, 4, 0], [0, 3, 7, 4], ec=BLUE, fc="#d9e9ff", lw=2)
    for x, y, t in [(1.5, -.35, "a"), (5, -.35, "b"), (-.35, 2, "b"),
                    (-.35, 5.5, "a"), (4.7, 1.8, "c"), (3.5, 3.5, "$c^2$")]:
        ax.text(x, y, t, color=INK, ha="center", va="center", fontsize=15)
    save(fig, "pythagorean-area")


def calculus():
    fig, (ax,) = panels([""], width=7, height=4)
    x = np.linspace(.4, 3.5, 400)
    ax.plot(x, x*x, c=BLUE, label="$x^2$")
    for h, ls in [(-1, "--"), (1, ":")]:
        ax.plot(x, 4+(4+h)*(x-2), ls=ls, color=RED, label=f"h = {h}")
    ax.plot(x, 4+4*(x-2), color=MINT, label="Tangent")
    ax.scatter([1, 2, 3], [1, 4, 9], color=INK, zorder=5)
    ax.set(xlim=(.4, 3.5), ylim=(-1, 12))
    ax.legend()
    save(fig, "derivative-tangent")
    fig, axes = panels(["Left endpoints", "Right endpoints"])
    t = np.arange(6)/2
    for i, ax in enumerate(axes):
        ax.bar(t, 2*t+i, width=.5, align="edge", color="#d9e9ff", edgecolor=BLUE)
        ax.plot([0, 3], [0, 6], color=RED)
        ax.set(xlabel="Time (s)", ylabel="Velocity (m/s)", ylim=(0, 6.4))
    save(fig, "integral-area")


if __name__ == "__main__":
    functions()
    geometry()
    calculus()
