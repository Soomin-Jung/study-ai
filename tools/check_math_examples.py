"""Independent numerical checks of selected textbook examples. Run with Python 3."""
from cmath import exp as cexp
from fractions import Fraction as F
from itertools import product
from math import cos, e, exp, factorial, fsum, isclose, log, log1p, pi, sin


def near(actual, expected):
    if not isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-12):
        raise AssertionError((actual, expected))


def growth():
    near(6*2**30/(50*10**9), 0.12884901888)
    for n in range(2, 501):
        if not 1-1/n <= n*log1p(1/n) <= 1:
            raise AssertionError(n)
    for i in range(-100, 101):
        x = i/100
        if abs(x) <= .5 and abs(log1p(x)-x) > x*x + 1e-15:
            raise AssertionError(x)
        for n in (1, 2, 3):
            poly = fsum(x**j/factorial(j) for j in range(n+1))
            if abs(exp(x)-poly) > e*abs(x)**(n+1)/factorial(n+1) + 1e-14:
                raise AssertionError((x, n))
    for a,b,h,k in product((-2,1),(-3,2),(-1,0,1),(-1,0,1)):
        x = h+exp(-k/a)/b
        near(a*log(b*(x-h))+k, 0)


def waves():
    for j in range(-24, 25):
        a = j*pi/12
        near(cos(a/2)**2, (1+cos(a))/2)
        near(sin(a/2)**2, (1-cos(a))/2)
        near(sin(a-pi/2), -cos(a))
        near(cos(a+pi/2), -sin(a))
        near(cos(4*pi*j/8), cos(20*pi*j/8))
    for x in (pi/6, 5*pi/6):
        near(2*sin(2*x-pi/2)+1, 0)
    for w,h in ((1,0),(2,0),(2,pi/4)):
        for j in range(-4,5):
            near(cos(w*(h+(j+.5)*pi/w-h)), 0)
    n = 32
    samples = [3*cos(2*pi*j/n)+2*sin(4*pi*j/n) for j in range(n)]
    for k in range(-n//2,n//2):
        value = sum(x*cexp(-2j*pi*k*j/n) for j,x in enumerate(samples))/n
        near(abs(value-{-2:1j, -1:1.5, 1:1.5, 2:-1j}.get(k,0)), 0)


def inference():
    x = [1,2,3]
    y = [2,3,5]
    residual = [b-a*F(23,14) for a,b in zip(x,y)]
    near(sum(a*b for a,b in zip(x,residual)),0)
    # Exhaust all equally likely binary samples, including the two constant ones.
    for n in range(2,9):
        variances = []
        for sample in product((0,1),repeat=n):
            mean = F(sum(sample),n)
            variances.append(sum((a-mean)**2 for a in sample)/(n-1))
        near(sum(variances)/len(variances),.25)
    for offset, expected in [(0,2),(5,101)]:
        combined = [2+99*(i<5)+99*(offset<=i<offset+5) for i in range(100)]
        near(sorted(combined)[94],expected)
    p,q = [.7,.2,.1],[.4,.4,.2]
    h = -sum(a*log(a) for a in p)
    ce = -sum(a*log(b) for a,b in zip(p,q))
    near(ce-h,sum(a*log(a/b) for a,b in zip(p,q)))
    near(ce, .9856054499301495)
    near(h, .8018185525433373)
    for z in ([1e20,1e20],[1000.,1001.,999.]):
        shifted = [t-max(z) for t in z]
        scale = log(sum(map(exp,shifted)))
        near(sum(exp(t-scale) for t in shifted),1)
    near(1e20-(1e20+log(2)), 0)


def algebra():
    # Exact rational arithmetic. Check signs, exclusions and squaring separately.
    for i in range(-80, 81):
        x = F(i, 8)
        near(2*x**3-3*x**2+5, (x-2)*(2*x*x+x+2)+9)
        if x != 1:
            near((x*x-1)/(x-1), x+1)
        if x != -1:
            near((x-2)/(x+1) > 0, x < -1 or x > 2)
            near((x-2)**2/(x+1) <= 0, x < -1 or x == 2)
        if x >= -2:
            near((x+2)**.5 > x, x < 2)
        near(sum((y-x)**2 for y in [1, 2, 6]), 14+3*(x-3)**2)
        if x > 0 and x != 1:
            near(log(4, x) > 2, 1 < x < 2)
        if x:
            near(log(x*x), 2*log(abs(x)))
    for a, b, c, d in product(range(-2, 3), repeat=4):
        if a:
            for x in (-3, 0, 2):
                near(4*a*(a*x*x+b*x+c), (2*a*x+b)**2-(b*b-4*a*c))
        det = a*d-b*c
        if det:
            u, v = 5, 1
            x, y = F(d*u-b*v, det), F(a*v-c*u, det)
            near(a*x+b*y, u)
            near(c*x+d*y, v)
    for n in range(1, 51):
        near(sum(F(18*i, n*n) for i in range(n)), 9-F(9, n))
        near(sum(F(18*i, n*n) for i in range(1, n+1)), 9+F(9, n))
    for k in range(-16, 17):
        x = k*pi/8
        near(sin(x+pi/2), cos(x))
        near(sin(2*x+pi/2), cos(2*x))
    near(log(2)/log(1.2), 3.8017840169239308)
    near(log1p(exp(-1)), .31326168751822286)


if __name__ == '__main__':
    algebra()
    growth()
    waves()
    inference()
    print('OK: selected algebra, growth, wave, linear algebra, probability and loss examples')
