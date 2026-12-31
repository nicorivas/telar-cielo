#!/usr/bin/env python3
"""El cielo de cualquier lugar y momento, en varias proyecciones.

    cielo.py --pagina   lo que telar abre: un lienzo con app.html
    cielo.py armar      arma app.html desde web/plantilla.html y datos/ (los datos van dentro: el lienzo no tiene red)
"""
import json
import os
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent

# nombres en español de las estrellas más conocidas (el catálogo trae los de la IAU)
ES = {
    "Sirius": "Sirio", "Canopus": "Canopo", "Arcturus": "Arturo", "Procyon": "Proción",
    "Aldebaran": "Aldebarán", "Spica": "Espiga", "Pollux": "Pólux", "Regulus": "Régulo",
    "Castor": "Cástor", "Polaris": "Polar", "Rigil Kentaurus": "Alfa Centauri", "Achernar": "Achernar",
    "Fomalhaut": "Fomalhaut", "Deneb": "Deneb", "Vega": "Vega", "Capella": "Capella", "Rigel": "Rigel",
    "Betelgeuse": "Betelgeuse", "Altair": "Altair", "Antares": "Antares", "Algol": "Algol", "Toliman": "",
}


def iconos(plantilla):
    """Codicons (la letra de íconos de telar), recortada a los glifos que usa la página, en woff2 y base64."""
    import base64, io, re
    from fontTools import subset
    from fontTools.ttLib import TTFont
    usados = {int(h, 16) for h in re.findall(r"&#x(e[0-9a-f]{3});|\\u\{(e[0-9a-f]{3})\}", plantilla) for h in h if h}
    fuente = TTFont(AQUI / "datos/codicon.ttf")
    recorte = subset.Subsetter(subset.Options(flavor="woff2"))
    recorte.populate(unicodes=usados)
    recorte.subset(fuente)
    fuente.flavor = "woff2"
    salida = io.BytesIO(); fuente.save(salida)
    return base64.b64encode(salida.getvalue()).decode()


def memoria():
    """Dónde recuerda la app lo elegido (la vista, el lugar, la fecha de nacimiento): el lienzo de telar no tiene localStorage."""
    d = pathlib.Path(os.environ.get("XDG_STATE_HOME") or pathlib.Path.home() / ".local/state") / "telar-cielo"
    d.mkdir(parents=True, exist_ok=True)
    return str(d / "memoria.json")


def armar():
    estrellas = json.loads((AQUI / "datos/stars.6.json").read_text())["features"]
    nombres = json.loads((AQUI / "datos/starnames.json").read_text())
    lineas = json.loads((AQUI / "datos/constellations.lines.json").read_text())["features"]
    conste = json.loads((AQUI / "datos/constellations.json").read_text())["features"]

    estrellas.sort(key=lambda f: f["properties"]["mag"])
    S, N = [], {}
    for i, f in enumerate(estrellas):
        ra, dec = f["geometry"]["coordinates"]
        bv = f["properties"].get("bv") or "0.6"
        S += [round(ra % 360, 3), round(dec, 3), round(f["properties"]["mag"], 2), round(float(bv), 2)]
        n = nombres.get(str(f["id"]))
        if n:
            propio = ES.get(n["name"], n["name"])
            desig = (n.get("desig") or "").strip()
            desig = f"{desig} {n['c']}" if desig and n.get("c") else ""
            if propio or desig:
                N[i] = [propio, desig]
    L = []
    for f in lineas:
        L.append([f["id"], [[round(c, 3) for p in tramo for c in (p[0] % 360, p[1])] for tramo in f["geometry"]["coordinates"]]])
    C = [[f["id"], f["properties"]["es"], f["geometry"]["coordinates"][0] % 360, f["geometry"]["coordinates"][1]] for f in conste]

    # distancias en años luz (0: sin medir) y familias, con las estrellas por su índice en S (familias.py)
    fam = json.loads((AQUI / "datos/familias.json").read_text())
    indice = {f["id"]: i for i, f in enumerate(estrellas)}
    A = [round(al, 2) if (al := fam["dist"].get(str(f["id"]), 0) * 3.26156) < 130 else round(al) for f in estrellas]
    F = [[f["nombre"], f["tipo"], f["edad"], int(float(f"{f['pc'] * 3.26156:.2g}")), [indice[h] for h in f["hip"]]] for f in fam["familias"]]

    datos = json.dumps({"S": S, "N": N, "L": L, "C": C, "A": A, "F": F, "Z": json.loads((AQUI / "datos/sol.json").read_text())["manchas"]}, ensure_ascii=False, separators=(",", ":"))
    plantilla = (AQUI / "web/plantilla.html").read_text()
    pagina = plantilla.replace("/*DATOS*/null", datos).replace("/*ICONOS*/", iconos(plantilla))
    (AQUI / "app.html").write_text(pagina)
    print(f"app.html: {len(estrellas)} estrellas, {len(N)} con nombre, {len(L)} figuras, "
          f"{(AQUI / 'app.html').stat().st_size // 1024} KB")


if __name__ == "__main__":
    if "--pagina" in sys.argv:
        print(json.dumps({"titulo": "cielo", "subtitulo": "el cielo de cualquier lugar y momento, en catorce proyecciones y en carta astral",
                          "bloques": [{"lienzo": {"archivo": str(AQUI / "app.html"), "alto": "lleno", "memoria": memoria()}}]}, ensure_ascii=False))
    elif sys.argv[1:2] == ["armar"]:
        armar()
    else:
        print(__doc__)
