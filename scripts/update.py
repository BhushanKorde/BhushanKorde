"""Refresh the city, fish and snake panels in README.md."""
import os
from pathlib import Path
import city, fish, graphs

city.ACCENT = fish.ACCENT = "#a78bfa"
fish.CELLS[:] = fish.palette(fish.ACCENT)
data = city.fetch("BhushanKorde", os.environ["GITHUB_TOKEN"])
out = Path("profile/activity")
out.mkdir(parents=True, exist_ok=True)
(out / "city.svg").write_text(city.render(data), encoding="utf-8")
(out / "fish.svg").write_text(fish.render(data["weeks"], data["total"]), encoding="utf-8")
for n, svg in graphs.render(data["weeks"]).items():
    (out / f"{n}.svg").write_text(svg, encoding="utf-8")
imgs = "\n\n".join(f'<p align="center"><img width="100%" src="profile/activity/{n}.svg" alt="{n} contribution animation"></p>'
                   for n in ("city", "monthly", "weekday", "growth", "fish", "snake"))
readme = Path("README.md")
before, rest = readme.read_text(encoding="utf-8").split("<!-- activity -->")
after = rest.split("<!-- /activity -->")[1]
readme.write_text(f"{before}<!-- activity -->\n{imgs}\n<!-- /activity -->{after}", encoding="utf-8")
