"""Rebuild both figures using Python's standard library."""
from pathlib import Path
from math import isclose
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent / 'assets'
root.mkdir(exist_ok=True)
blue, red, green, gray = '#2054ab', '#b44215', '#00765d', '#ccd6e1'


def start(title):
    global svg
    svg = ET.Element('svg', xmlns='http://www.w3.org/2000/svg',
                     viewBox='0 0 600 390')
    ET.SubElement(svg, 'title').text = title
    ET.SubElement(svg, 'rect', width='600', height='390', fill='white')
    label(30, 32, title)


def label(x, y, s, color='#19334f'):
    ET.SubElement(svg, 'text', x=str(x), y=str(y), fill=color,
                  style='font: 18px sans-serif').text = str(s)


def line(points, color=gray, width=1):
    coords = ' '.join(f'{x:.3f},{y:.3f}' for x, y in points)
    ET.SubElement(svg, 'polyline', points=coords, fill='none',
                  stroke=color, **{'stroke-width': str(width)})


def save(name):
    path = root / ('spectral-' + name + '.svg')
    ET.ElementTree(svg).write(path, encoding='utf-8')
    ET.parse(path)


start('두 고유방향과 수평 벡터의 변환')
for i in range(-1, 4):
    line([(156+70*i, 60), (156+70*i, 340)])
    line([(86, 270-70*i), (366, 270-70*i)])
    label(151+70*i, 363, i)
    label(53, 276-70*i, i)
for x, y, color, name, height in [
        (1, 1, blue, '3배', 94), (1, -1, green, '1배', 145),
        (1, 0, red, '방향 변화', 196)]:
    a, b = 2*x+y, x+2*y
    if y:
        assert (a,b) == ((3,3) if y == 1 else (1,-1))
    else:
        assert (a,b) == (2,1)
    end = (156+70*a, 270-70*b)
    line([(156,270), end], color, 4)
    if not y:
        line([(156,270),(226,270)], red, 3)
    for cx,cy,r,fill in [(*end,7,color),(156+70*x,270-70*y,4,'white')]:
        ET.SubElement(svg,'circle',cx=str(cx),cy=str(cy),r=str(r),
                      fill=fill,stroke=color)
    label(394,height,name,color)
    label(394,height+22,f'({x},{y}) → ({a},{b})',color)
label(394,277,'○ 변환 전')
label(394,304,'● 변환 후')
save('directions')

start('평균제곱오차와 반복 횟수')
for i in range(6):
    line([(70,318-50*i),(550,318-50*i)])
    label(22,324-50*i,f'{i/5:.1f}')
    label(62+96*i,343,10*i)
for j,(eta,color,name) in enumerate([
        (.5,blue,'0.5'),(.05,red,'0.05'),(None,green,'1/(t+1)')]):
    m = 1
    points = []
    for t in range(51):
        step = eta or 1/(t+1)
        if eta:
            a = (1-eta)**(2*t)
            expected = a + eta*(1-a)/(2-eta)
        else:
            expected = 1/t if t else 1
        assert isclose(m,expected)
        points.append((70+9.6*t,318-250*m))
        m = (1-step)**2*m+step**2
    line(points,color,3)
    label(65+j*168,377,'η = '+name,color)
save('schedule')
