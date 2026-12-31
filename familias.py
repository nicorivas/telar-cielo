#!/usr/bin/env python3
"""Qué estrellas de la app están juntas de verdad: distancias y familias (cúmulos y asociaciones).

    familias.py <hygdata_v41.csv>    escribe datos/familias.json

El catálogo es HYG v4.1 (https://github.com/astronexus/HYG-Database, 34 MB; no se guarda aquí). Las familias son las
conocidas en la literatura; la pertenencia se decide aquí, estrella por estrella, con dos métodos:
  compacta   cerca del centro en el cielo, a una distancia parecida y con el mismo movimiento propio
  extendida  dentro de una región galáctica y con la velocidad del grupo (la tangencial: la radial falla en las binarias)
Son candidatas por posición y movimiento, no una lista oficial de miembros.
"""
import csv, json, math, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
R = math.pi / 180
G = ((-0.0548755604, -0.8734370902, -0.4838350155), (0.4941094279, -0.4448296300, 0.7469822445), (-0.8676661490, -0.1980763734, 0.4559837762))
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
gal = lambda v: [dot(f, v) for f in G]

# compactas: centro (AR, Dec), radio en grados, distancia mínima y máxima (pc), movimiento propio (mas/año) y tolerancia
COMPACTAS = [
    ("Pléyades", 56.75, 24.12, 3, (105, 165), (20, -45), 8, 100, "cúmulo abierto", ""),
    ("Híades", 66.75, 15.87, 14, (38, 56), None, 3.5, 650, "cúmulo abierto", ""),   # cerca y extensa: por velocidad
    ("Cúmulo de Coma", 186.0, 26.0, 6, (70, 105), (-12, -9), 5, 600, "cúmulo abierto", ""),
    ("Cúmulo de Alfa Persei", 52.0, 49.0, 5, (140, 220), (23, -26), 7, 80, "cúmulo abierto", ""),
    ("Pléyades del Sur", 160.7, -64.4, 4, (120, 185), (-17.5, 10.5), 6, 45, "cúmulo abierto, IC 2602", ""),
    ("Cúmulo de Ómicron Velorum", 130.1, -53.0, 4, (120, 185), (-25, 23), 6, 45, "cúmulo abierto, IC 2391", ""),
    ("Cúmulo NGC 2451", 115.8, -38.0, 3, (150, 250), (-21, 15), 6, 45, "cúmulo abierto", ""),
    ("Cúmulo de Ptolomeo", 268.45, -34.8, 1.5, (180, 400), (3, -5.4), 4, 220, "cúmulo abierto, M7", ""),
    ("Orión OB1", 83.5, -2.5, 8.5, (180, 900), (0.8, -0.5), 4.6, 8, "asociación de estrellas jóvenes", "OB"),
    ("Vela OB2", 122.5, -47.5, 6, (230, 600), (-6, 9), 4, 15, "asociación de estrellas jóvenes", "OBW"),
]
# distancia del grupo (pc), de la literatura: la paralaje de cada estrella lejana es demasiado ruidosa para promediarla
PC = {"Pléyades": 136, "Híades": 47, "Cúmulo de Coma": 86, "Cúmulo de Alfa Persei": 175, "Pléyades del Sur": 152,
      "Cúmulo de Ómicron Velorum": 151, "Cúmulo NGC 2451": 193, "Cúmulo de Ptolomeo": 280, "Orión OB1": 385, "Vela OB2": 380,
      "Familia de la Osa Mayor": 25, "Escorpio-Centauro: Escorpio": 145, "Escorpio-Centauro: Lobo": 140, "Escorpio-Centauro: Cruz": 118}
# miembros reconocidos que el corte pierde: Dschubba es binaria y su compañera le contamina el movimiento medido
SIEMPRE = {78401: "Escorpio-Centauro: Escorpio"}
VEL = {"Híades": (-42.0, -19.0, -1.0)}
# extendidas: región galáctica (l, b), distancia, velocidad UVW (km/s) y tolerancia (km/s)
EXTENDIDAS = [
    ("Familia de la Osa Mayor", (90, 150), (40, 75), (21, 31), (14, 2, -9), 5, 400, "grupo en movimiento", ""),
    ("Escorpio-Centauro: Escorpio", (343, 361), (9, 31), (100, 220), (-6.4, -15.9, -7.4), 9, 10, "asociación de estrellas jóvenes", "OBAM"),
    ("Escorpio-Centauro: Lobo", (312, 350), (0, 26), (95, 200), (-5.1, -19.7, -4.6), 6, 16, "asociación de estrellas jóvenes", "OBA"),
    ("Escorpio-Centauro: Cruz", (285, 312), (-10, 21), (85, 160), (-7.8, -20.7, -6.0), 6, 16, "asociación de estrellas jóvenes", "OBA"),
]


def tangencial(uvw, n, este, norte):   # la velocidad de un grupo, vista desde aquí hacia n
    return dot(uvw, gal(este)), dot(uvw, gal(norte))


def main(ruta):
    ids = {f["id"] for f in json.loads((AQUI / "datos/stars.6.json").read_text())["features"]}
    dist, fam, usados = {}, [], set()
    est = []
    for r in csv.DictReader(open(ruta)):
        if not r["hip"] or int(r["hip"]) not in ids: continue
        h, d = int(r["hip"]), float(r["dist"])
        if d >= 1e5: continue                     # sin paralaje útil
        dist[h] = round(d, 3 if d < 40 else 1)   # las cercanas, finas: de ahí sale en qué año llega la luz
        a, e = float(r["ra"]) * 15 * R, float(r["dec"]) * R
        n = (math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))
        este, norte = (-math.sin(a), math.cos(a), 0), (-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e))
        g = gal(n)
        est.append(dict(h=h, d=d, n=n, este=este, norte=norte, l=math.atan2(g[1], g[0]) / R % 360, b=math.asin(g[2]) / R,
                        pm=(float(r["pmra"]), float(r["pmdec"])), sp=(r["spect"] or " ")[0], nom=r["proper"] or (r["bayer"] + r["flam"] + " " + r["con"]), mag=float(r["mag"])))

    def cinematica(s, uvw, tol):
        vt = [4.74047e-3 * m * s["d"] for m in s["pm"]]
        return math.dist(vt, tangencial(uvw, s["n"], s["este"], s["norte"])) < tol

    def agregar(nombre, tipo, edad, S):
        S = [s for s in S if s["h"] not in usados]
        usados.update(s["h"] for s in S)
        ds = sorted(s["d"] for s in S)
        fam.append(dict(nombre=nombre, tipo=tipo, edad=edad, pc=PC[nombre], hip=[s["h"] for s in S]))
        print(f"{nombre}: {len(S)}, {ds[len(ds)//2] if ds else 0:.0f} pc  " + ", ".join(f"{s['nom'].strip()} {s['d']:.0f}" for s in sorted(S, key=lambda s: s["mag"])[:14]))

    for nombre, ra, de, rad, (d0, d1), pm, tol, edad, tipo, sp in COMPACTAS:
        c = (math.cos(de * R) * math.cos(ra * R), math.cos(de * R) * math.sin(ra * R), math.sin(de * R))
        agregar(nombre, tipo, edad, [s for s in est if dot(c, s["n"]) > math.cos(rad * R) and d0 < s["d"] < d1 and (not sp or s["sp"] in sp)
                and (cinematica(s, VEL[nombre], tol) if pm is None else math.dist(pm, s["pm"]) < tol)])
    for nombre, (l0, l1), (b0, b1), (d0, d1), uvw, tol, edad, tipo, sp in EXTENDIDAS:
        agregar(nombre, tipo, edad, [s for s in est if (l0 <= s["l"] <= l1 or l0 <= s["l"] + 360 <= l1) and b0 <= s["b"] <= b1 and d0 < s["d"] < d1
                and (not sp or s["sp"] in sp) and (cinematica(s, uvw, tol) or SIEMPRE.get(s["h"]) == nombre)])
    (AQUI / "datos/familias.json").write_text(json.dumps({"dist": dist, "familias": fam}, ensure_ascii=False, separators=(",", ":")))
    print(len(dist), "con distancia de", len(ids))


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) > 1 else print(__doc__)
