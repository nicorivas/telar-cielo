#!/usr/bin/env python3
"""Las manchas del Sol, mes a mes desde 1749, para el modo «vida».

    sol.py <observed-solar-cycle-indices.json>    escribe datos/sol.json

El archivo es https://services.swpc.noaa.gov/json/solar-cycle/observed-solar-cycle-indices.json (NOAA/SWPC), cuya columna
`ssn` es la serie internacional de WDC-SILSO, Observatorio Real de Bélgica. Volver a correrlo agrega los meses nuevos.
"""
import json, pathlib, sys

def main(ruta):
    filas = json.loads(pathlib.Path(ruta).read_text())
    for k, f in enumerate(filas):             # meses seguidos y con dato, o las fechas de la página se corren
        a, m = map(int, f["time-tag"].split("-"))
        assert a * 12 + m - 1 == 1749 * 12 + k and f["ssn"] >= 0, f
    destino = pathlib.Path(__file__).resolve().parent / "datos/sol.json"
    destino.write_text(json.dumps({"desde": 1749, "manchas": [round(f["ssn"]) for f in filas]}, separators=(",", ":")))
    print(len(filas), "meses, hasta", filas[-1]["time-tag"])

if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) > 1 else print(__doc__)
