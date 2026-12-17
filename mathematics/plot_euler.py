"""Generate the four Euler panels with the standard library."""
from math import exp
from pathlib import Path
import xml.etree.ElementTree as ET


def draw():
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox="0 0 680 494")
    ET.SubElement(svg, "title").text = "Exact decay and forward Euler at four step sizes"
    ET.SubElement(svg, "rect", width="680", height="494", fill="white")

    def label(x, y, value, color="#192942"):
        ET.SubElement(svg, "text", x=str(x), y=str(y), fill=color,
                      style="font: 16px sans-serif").text = value

    def curve(points, color, width, dash="none"):
        ET.SubElement(svg, "polyline", fill="none", stroke=color, points=" ".join(
            f"{x:.2f},{y:.2f}" for x, y in points),
            **{"stroke-width": str(width), "stroke-dasharray": dash})

    blue, red = "#1757a4", "#b63d16"
    label(24, 25, "x(t) = exp(−t)", blue)
    label(315, 25, "● Euler     x(n+1) = (1 − h) x(n)", red)
    for index, h in enumerate((0.5, 1, 1.5, 2)):
        left, mid = 44 + index % 2 * 334, 154 + index // 2 * 226
        label(left, mid - 90, f"h = {h} s")
        for v in (-1, 0, 1):
            y = mid - 69*v
            curve([(left, y), (left+264, y)], "#b9c6d8", 1)
            label(left-26, y+5, str(v))
        for t in (0, 2, 4, 6):
            x = left+44*t
            curve([(x, mid-69), (x, mid+69)], "#dbe3ed", 1)
            label(x-4, mid+93, str(t))
        label(left+108, mid+93, "t (s)")
        curve([(left+44*i/20, mid-69*exp(-i/20)) for i in range(121)], blue, 2.5)
        points = [(left+44*h*n, mid-69*(1-h)**n) for n in range(round(6/h)+1)]
        curve(points, red, 2, "5 4")
        for x, y in points:
            ET.SubElement(svg, "circle", cx=str(x), cy=str(y), r="3.6", fill=red)
    ET.indent(svg)
    out = Path(__file__).parent / "assets" / "euler-steps.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(ET.tostring(svg, encoding="unicode")+"\n", encoding="utf-8")


if __name__ == "__main__":
    draw()
