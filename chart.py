"""Write a self-contained figure from the rebuilt analysis."""
from html import escape

INK, TEAL, RUST, GRAY = "#162f46", "#006e69", "#b04c19", "#486175"


def figure(data):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="470" '
           'viewBox="0 0 940 470" role="img" aria-labelledby="title">',
           '<rect width="940" height="470" rx="14" fill="#f5f8fa"/>']

    def label(x, y, text, size=18, color=INK, weight=400, anchor="start"):
        svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial,sans-serif" '
                   f'font-size="{size}" fill="{color}" font-weight="{weight}" '
                   f'text-anchor="{anchor}">{escape(text)}</text>')

    def line(x, y, x2, y2, color="#cedae2", width=1):
        svg.append(f'<line x1="{x:.1f}" x2="{x2:.1f}" y1="{y:.1f}" y2="{y2:.1f}" '
                   f'stroke="{color}" stroke-width="{width}"/>')

    def dot(x, y, color):
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{color}" '
                   'stroke="#fff" stroke-width="2"/>')

    svg.append('<title id="title">Annual median temperature anomalies by coverage rule</title>')
    label(34, 46, "The trend holds under both coverage rules", 29, INK, 700)
    label(34, 80, "Annual median temperature anomaly in °C relative to 1951–1980", 19, GRAY)
    for x, color, name in [(44, TEAL, "Fixed panel · 158 places"),
                           (410, RUST, "All available · 185 to 217 places")]:
        dot(x, 116, color)
        label(x+17, 122, name, 18, color, 700)

    def point(year, value):
        return 96 + (year-1961)*12.95, 344 - value*124

    for tick in [-0.5, 0, 0.5, 1, 1.5]:
        _, y = point(1961, tick)
        label(74, y+6, f"{tick:.1f}", 17, GRAY, 400, "end")
        line(96, y, 888, y, "#90a7b8" if tick == 0 else "#cedae2")
    for year in [1961, 1970, 1980, 1990, 2000, 2010, 2022]:
        x, _ = point(year, 0)
        label(x, 440, str(year), 17, GRAY, 400, "middle")
    for key, color in [("available", RUST), ("fixed", TEAL)]:
        points = [point(row["year"], row[key]) for row in data]
        path = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        dash = ' stroke-dasharray="7 3"' if key == "available" else ""
        svg.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" '
                   f'stroke-linejoin="round"{dash} points="{path}"/>')
    svg.append("</svg>")
    return "\n".join(svg) + "\n"
