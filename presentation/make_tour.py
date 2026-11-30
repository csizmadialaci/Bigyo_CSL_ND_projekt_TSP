"""A címdia ábrája: a légvonalas optimum a városok koordinátáin (tour.tex)."""
import csv, json, math

cities = list(csv.DictReader(open("../cities.csv", encoding="utf-8")))
tour = json.load(open("../known_optima.json"))["air"]["tour"]

lat0 = 47.5
xs = [float(c["lon"]) * math.cos(math.radians(lat0)) for c in cities]
ys = [float(c["lat"]) for c in cities]
scale = 7.0 / (max(xs) - min(xs))                 # a rajz 7,0 cm széles
pt = [((x - min(xs)) * scale, (y - min(ys)) * scale) for x, y in zip(xs, ys)]

out = ["% generálva: make_tour.py"]
path = " -- ".join(f"({pt[i][0]:.3f},{pt[i][1]:.3f})" for i in tour)
out.append(f"\\draw[line width=1.1pt, line join=round, color=ink!85] {path} -- cycle;")
for i, (x, y) in enumerate(pt):
    style = "fill=orange" if i == 0 else "fill=ink"
    r = "2.6pt" if i == 0 else "1.7pt"
    out.append(f"\\fill[{style}] ({x:.3f},{y:.3f}) circle ({r});")
open("tour.tex", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(tour), "város")
