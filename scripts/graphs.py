"""Monthly, weekday and running-total graphs from the contribution calendar."""
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
DAYS = "Sun Mon Tue Wed Thu Fri Sat".split()

def text(x, y, s, size=13, fill="#c7cbe0"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif">{s}</text>'

def panel(title, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260">'
            '<style>.b{transform-box:fill-box;transform-origin:bottom;animation:g 1.4s ease-out both}@keyframes g{from{transform:scaleY(0)}}'
            '.l{stroke-dasharray:1000;animation:d 3s ease-out both}@keyframes d{from{stroke-dashoffset:1000}}</style>'
            '<rect width="900" height="260" rx="12" fill="#0d0f1f"/>' + text(450, 30, title, 17, "#fff") + body + '</svg>')

def bars(title, labels, values, color):
    top, step = max(values) or 1, 840 / len(values)
    body = ""
    for i, (label, v) in enumerate(zip(labels, values)):
        x, h = 30 + i * step, 160 * v / top
        body += (f'<rect class="b" x="{x + step * .2}" y="{220 - h}" width="{step * .6}" height="{h}" rx="4" fill="{color}"/>'
                 + text(x + step / 2, 212 - h, v) + text(x + step / 2, 242, label))
    return panel(title, body)

def line(title, values, color):
    top = values[-1] or 1
    pts = " ".join(f"{30 + i * 840 / (len(values) - 1):.1f},{230 - 170 * v / top:.1f}" for i, v in enumerate(values))
    return panel(title, f'<polyline class="l" pathLength="1000" points="{pts}" fill="none" stroke="{color}" stroke-width="3"/>'
                 + text(840, 52, values[-1], 15, color))

def render(weeks):
    days = [d for w in weeks for d in w["contributionDays"]]
    months, week = {}, [0] * 7
    total, running = 0, []
    for d in days:
        months[d["date"][:7]] = months.get(d["date"][:7], 0) + d["contributionCount"]
        week[d["weekday"]] += d["contributionCount"]
        total += d["contributionCount"]
        running.append(total)
    keys = sorted(months)[-12:]
    return {
        "monthly": bars("Contributions by month", [MONTHS[int(k[5:]) - 1] for k in keys], [months[k] for k in keys], "#a78bfa"),
        "weekday": bars("Contributions by weekday", DAYS, week, "#60a5fa"),
        "growth": line("Running total, past year", running, "#34d399"),
    }
