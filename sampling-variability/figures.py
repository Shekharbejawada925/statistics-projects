"""Build accessible, static SVG figures directly from the case study CSVs."""

from html import escape
from statistics import median

from summarize import HERE, load_grants, load_groups

INK, MUTED, GRID = "#122D43", "#455E70", "#D2E1E6"
TEAL, ORANGE = "#00786E", "#BB4822"


class Figure:
    def __init__(self, title, description, height):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" '
            f'viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="desc">{escape(description)}</desc>',
            '<rect width="100%" height="100%" fill="#F4F8F9"/>',
            '<g font-family="Arial, sans-serif">',
        ]

    def text(self, x, y, value, size=18, color=INK, bold=False, anchor="start"):
        self.parts.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">'
            f'{escape(str(value))}</text>'
        )

    def line(self, x1, y1, x2, y2, color=GRID, width=1):
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                          f'stroke="{color}" stroke-width="{width}"/>')

    def dot(self, x, y, label):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{TEAL}" '
                          f'stroke="white" stroke-width="1.2">'
                          f'<title>{escape(label)}</title></circle>')

    def xml(self):
        return "\n".join(self.parts + ["</g>", "</svg>", ""])


def lanes(values):
    """Offset close dots vertically while keeping each x coordinate exact."""
    placed = []
    for x in values:
        lane = 0
        while any(k == lane and abs(x - prev) < 16 for prev, k in placed):
            lane += 1
        placed.append((x, lane))
    return [k for _, k in placed]


def correlations(groups):
    fig = Figure("Enrollment and teacher count across 30 samples",
                 "Each dot is one rounded Pearson r. The five-school samples "
                 "have the widest range. Columns show the median and range width.", 414)
    fig.text(30, 42, "Enrollment and teacher count", 27, bold=True)
    fig.text(30, 72, "Each dot shows one sample. Stacked dots have similar or equal values.", 19, MUTED)
    fig.text(30, 117, "Schools", 18, MUTED, True)
    fig.text(136, 117, "Pearson correlation", 18, MUTED, True)
    for x, label in [(840, "Median"), (953, "Width")]:
        fig.text(x, 117, label, 18, MUTED, True, "end")
    for i in range(8):
        x = 136 + 85 * i
        fig.line(x, 136, x, 335)
        fig.text(x, 359, f"{(i + 3) / 10:.1f}", 17, MUTED, anchor="middle")
    for i, group in enumerate(groups):
        y = 169 + 74 * i
        fig.text(32, y + 7, group.size, 22, INK, True)
        xs = [round(136 + (float(r) - 0.3) * 850, 1) for r in group.pearson]
        fig.line(min(xs), y, max(xs), y, "#9ACAC4", 3)
        # Balance stacked markers above and below a common baseline.
        for sample, x, lane in zip(group.samples, xs, lanes(xs)):
            dy = ((lane + 1) // 2) * (16 if lane % 2 == 0 else -16)
            fig.dot(x, y + dy, f"Sample {sample.number}, r = {sample.pearson}")
        fig.text(840, y + 7, f"{median(group.pearson):.2f}", 22, INK, True, "end")
        fig.text(953, y + 7, f"{group.width:.3f}", 22, ORANGE, True, "end")
    fig.text(30, 395, "Dots and medians use Figure 1 labels. Widths use the more precise endpoints in Table 5.", 17, MUTED)
    return fig.xml()


def grants(rows):
    fig = Figure("Grant receipt by enrollment",
                 "The share receiving grants falls from 67% to 10% as grant amounts "
                 "among users rise from INR 18,490 to INR 1,356,835.", 352)
    fig.text(30, 42, "Who received a grant, and how much?", 27, bold=True)
    fig.text(30, 88, "Students", 18, MUTED, True)
    fig.text(205, 88, "Schools receiving a grant", 18, TEAL, True)
    fig.text(570, 88, "Mean received by grant users (INR)", 18, ORANGE, True)
    for i, row in enumerate(rows):
        y = 128 + 49 * i
        fig.text(30, y + 6, row.label, 20, INK, True)
        for start, width, frac, color, value, end in [
            (205, 236, row.received_pct / 100, TEAL, f"{row.received_pct}%", 503),
            (570, 250, row.mean_received / 1500000, ORANGE, f"{row.mean_received:,}", 965)
        ]:
            fig.line(start, y, start + width, y, "#DBE5E8", 12)
            fig.line(start, y, round(start + width * frac, 2), y, color, 12)
            fig.text(end, y + 6, value, 20, INK, True, "end")
    fig.text(30, 328, "Source  /  Figure 3. Bars start at zero and span 100% on the left and INR 1,500,000 on the right.", 17, MUTED)
    return fig.xml()


if __name__ == "__main__":
    for name, svg in [("correlation-ranges", correlations(load_groups())),
                      ("grant-receipt", grants(load_grants()))]:
        (HERE / f"{name}.svg").write_text(svg, encoding="utf-8")
