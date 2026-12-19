"""SCR.12: productos de Open Food Facts vendidos en España, para el catálogo «Marcas».

Lee por stdin el volcado CSV (TSV) de https://world.openfoodfacts.org/data y escribe en
`salida` un JSON gzip con los que tienen EAN válido, nombre, marca y al menos `min_escaneos`
escaneos únicos. Las marcas blancas no se quitan aquí: lo hace la mezcla de la Pi (SCR.13),
que sabe qué marcas solo vende un súper.

Datos de Open Food Facts, licencia ODbL 1.0 (https://opendatacommons.org/licenses/odbl/1-0/).

    curl -sL https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz \
      | gunzip | python3 off_es.py off-es.json.gz [min_escaneos]
"""
import collections
import csv
import gzip
import json
import sys


MINIMO = 50_000  # menos productos = volcado roto o columnas cambiadas: no se publica


def main(salida, min_escaneos=1):
    csv.field_size_limit(sys.maxsize)
    filas = csv.reader(sys.stdin, delimiter="\t", quoting=csv.QUOTE_NONE)
    col = {n: i for i, n in enumerate(next(filas))}
    def campo(f, n):
        return f[col[n]].strip() if col[n] < len(f) else ""

    productos, escaneos = [], collections.Counter()
    for f in filas:
        if "en:spain" not in campo(f, "countries_tags").split(","):
            continue
        ean, nombre, marca = campo(f, "code"), campo(f, "product_name"), campo(f, "brands")
        if not (ean.isdigit() and len(ean) in (8, 12, 13, 14) and nombre and marca):
            continue
        n = int(campo(f, "unique_scans_n") or 0)
        escaneos[min(n, 100) // 5 * 5] += 1  # histograma para elegir el umbral
        if n < min_escaneos:
            continue
        productos.append({
            "ean": ean,
            "name": nombre,
            "brand": marca.split(",")[0].strip(),  # la primera es la comercial
            "quantity": campo(f, "quantity") or None,
            "image": campo(f, "image_url") or None,
            "scans": n,
        })

    if len(productos) < MINIMO:
        sys.exit(f"Solo {len(productos)} productos (mínimo {MINIMO}): no se publica")
    productos.sort(key=lambda p: -p["scans"])
    with gzip.open(salida, "wt", encoding="utf-8") as out:
        json.dump({"source": "Open Food Facts", "license": "ODbL-1.0",
                   "products": productos}, out, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(productos)} productos con ≥{min_escaneos} escaneos → {salida}", file=sys.stderr)
    print("España con EAN, nombre y marca, por escaneos (tramos de 5):",
          sorted(escaneos.items()), file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1], *(int(a) for a in sys.argv[2:3]))
