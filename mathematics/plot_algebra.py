"""Run python mathematics/plot_algebra.py with Matplotlib and NumPy."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / "assets"
BLUE, RED, INK, MINT = "#1757a4", "#bc4718", "#192942", "#007967"
mpl.rcParams.update({"svg.hashsalt": "algebra", "lines.linewidth": 2.5,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.labelcolor": INK, "axes.titlecolor": INK,
                     "axes.edgecolor": "#9aa8ba", "font.size": 12})


def panels(names, width=9, height=3.5):
    fig, axes = plt.subplots(1, len(names), figsize=(width, height), squeeze=False,
                             layout="constrained")
    for ax, name in zip(axes[0], names):
        ax.grid(color="#e2e8f0", lw=.8)
        ax.set_axisbelow(True)
        ax.axhline(0, c="#77879e", lw=1)
        ax.axvline(0, c="#77879e", lw=1)
        ax.set(xlabel="x", ylabel="y")
        ax.set_title(name, fontsize=13, pad=10)
    return fig, axes[0]


def save(fig, name):
    path = OUT / (name + ".svg")
    fig.savefig(path, metadata={"Date": None})
    path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")
    plt.close(fig)


def build():
    fig, axes = panels([r"$k=-1$", r"$k=0$", r"$k=1$"])
    x = np.linspace(0, 4, 401)
    for ax, k in zip(axes, [-1, 0, 1]):
        ax.set(xlim=(-.1, 4.1), ylim=(-1.5, 5.5), xticks=range(5))
        ax.axvline(2, c=MINT, ls=":", lw=1.4)
        ax.plot(x, (x-2)**2+k, c=BLUE)
        if k <= 0:
            roots = [1, 3] if k < 0 else [2]
            ax.scatter(roots, np.zeros(len(roots)), c=RED, zorder=4)
    save(fig, "algebra-discriminant")

    fig, (a, b) = panels([r"$y=(x^2-1)/(x-1)$", r"$y=(x-2)/(x+1)$"])
    a.plot([-4, 4], [-3, 5], c=BLUE)
    a.scatter(1, 2, s=90, ec=RED, fc="white", lw=2, zorder=4)
    a.annotate("(1, 2)", (1, 2), xytext=(-60, 10), textcoords="offset points")
    b.axvline(-1, c=RED, ls=":", lw=1.5)
    for x in [np.linspace(-4, -1.1, 500), np.linspace(-.9, 4, 500)]:
        b.plot(x, (x-2)/(x+1), c=BLUE)
    b.scatter([2], [0], c=MINT, zorder=4)
    for ax in (a, b):
        ax.set(xlim=(-4, 4), ylim=(-5, 5), xticks=range(-4, 5))
    save(fig, "algebra-domain")

    fig, axes = panels([r"$2x-y=1$", r"$2x+2y=8$", r"$2x+2y=10$"])
    x = np.linspace(0, 5, 200)
    for ax, y in zip(axes, [2*x-1, 4-x, 5-x]):
        ax.plot(x, 5-x, c=BLUE, lw=3.7)
        ax.plot(x, y, c=RED, ls="--")
        ax.set(xlim=(-.2, 5.2), ylim=(-.2, 5.2), aspect="equal",
               xticks=range(6), yticks=range(6))
    axes[0].scatter(2, 3, c=INK, zorder=4)
    axes[0].text(2.4, 2.95, "(2, 3)")
    save(fig, "algebra-systems")

    fig, (a, b) = panels([r"$y=x^2$", r"$y=\sqrt{x}$   and   $y=-\sqrt{x}$"], height=4)
    t = np.linspace(0, 2.25, 300)
    for sign, color, style in [(1, BLUE, "-"), (-1, RED, "--")]:
        a.plot(sign*t, t*t, c=color, ls=style)
        b.plot(t*t, sign*t, c=color, ls=style)
    a.axhline(4, c=MINT, ls=":", lw=2)
    b.axvline(4, c=MINT, ls=":", lw=2)
    a.scatter([-2, 2], [4, 4], c=INK, zorder=4)
    b.scatter([4, 4], [-2, 2], c=INK, zorder=4)
    a.set(xlim=(-2.6, 2.6), ylim=(-.2, 5.2), aspect="equal")
    b.set(ylim=(-2.6, 2.6), xlim=(-.2, 5.2), aspect="equal")
    save(fig, "algebra-inverse")

    fig, (a,) = panels([""], width=5, height=5)
    x = np.linspace(-3, np.log2(5), 512)
    a.plot(x, 2**x, c=BLUE, label=r"$2^x$")
    a.plot(2**x, x, c=RED, label=r"$\log_2 x$")
    a.plot([-3, 5], [-3, 5], "--", c=INK, lw=1, label="$y=x$")
    a.plot([2, 4], [4, 2], ":", lw=1, c=MINT)
    a.scatter([2, 4], [4, 2], c=[BLUE, RED], zorder=4)
    a.set(xlim=(-3, 5), ylim=(-3, 5), aspect="equal", xticks=range(-3, 6), yticks=range(-3, 6))
    a.legend(frameon=False, loc="upper left")
    save(fig, "exponents-logarithms")

    fig, (a,) = panels([""], width=7)
    p = np.geomspace(.001, 1, 500)
    a.plot(p, -np.log(p), c=BLUE)
    p = np.array([.01, .1, .8, 1])
    a.scatter(p, -np.log(p), c=RED, zorder=4)
    a.set(xlabel="Probability  p", ylabel="Loss  (nat)", xlim=(-.02, 1.02), ylim=(-.2, 5))
    save(fig, "negative-log")


if __name__ == "__main__":
    build()
