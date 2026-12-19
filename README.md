# alacenapp-data

Datos públicos del catálogo de AlacenApp, publicados con GitHub Pages.

Los genera el rastreador de la App, que corre una vez por semana. Estructura: `v1/index.json` y `v1/<súper>/catalog.json`.

URL base: https://salvatejero.github.io/alacenapp-data/v1/

Los datos se publican solo para que los use la App AlacenApp. No se concede licencia para reutilizarlos: los nombres, precios y fotos pertenecen a cada supermercado. Si eres titular y quieres que se retire tu catálogo, abre una issue en este repositorio.

## Open Food Facts (ODbL)

`v1/marcas.json` (catálogo «Marcas»: productos de marca de fabricante para supermercados sin catálogo) y el fichero `off-es.json.gz` de la release [`off`](https://github.com/salvatejero/alacenapp-data/releases/tag/off) contienen datos de [Open Food Facts](https://world.openfoodfacts.org), con licencia [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Esas dos bases de datos se publican con la misma licencia ODbL 1.0. Las fotos de Open Food Facts tienen licencia [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Los nombres y precios que vienen de cada supermercado siguen siendo suyos, como en el resto de este repositorio.
