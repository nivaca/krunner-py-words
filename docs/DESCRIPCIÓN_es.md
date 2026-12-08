# krunner-py-words 1.1.3: descripción

## Análisis

krunner-py-words lleva py-words, el diccionario latino del autor, a KRunner, el lanzador de KDE Plasma 6. Se escribe `pw` y una palabra latina, y sus entradas aparecen mientras se escribe, con el significado y las formas; `pw ~e friend` va en sentido contrario, del inglés o del español al latín. py-words tiene ventana y línea de comandos, pero para buscar una sola palabra sobraban las dos: KRunner está siempre a una tecla, y una palabra debía caber en una línea suya.

De ahí salieron los requisitos. Las respuestas tenían que llegar mientras se escribe, así que el diccionario debía quedar cargado. Debían coincidir con las de la ventana de py-words, con sus mismos ajustes (las glosas, las grafías cercanas). Enter tenía que abrir la misma búsqueda en la ventana, y otras acciones copiar el resultado, abrirlo en línea y abrir los ajustes, en inglés o en español. Después vinieron los de la publicación: un paquete para Fedora, cada versión firmada y comprobada antes de publicarse, y guardada en Zenodo.

Fue desarrollado por Nicolas Vaughan, profesor asociado de Literatura de la Facultad de Artes y Humanidades de la Universidad de los Andes (Bogotá, Colombia), entre octubre y diciembre de 2026. Es software libre, bajo la Licencia Pública General de GNU, versión 3 o posterior, como py-words. El software libre que usa, con sus autores y licencias, está en [TERCEROS_es.md](TERCEROS_es.md).

## Diseño

Son cuatro módulos de Python. `krunner_py_words.py` es el runner: implementa la interfaz `org.kde.krunner1` de D-Bus (Actions, Match, Run). `dictionary.py` convierte las respuestas de py-words en resultados breves y no sabe nada de D-Bus, así que se prueba solo. `runner_settings.py` guarda los ajustes en `~/.config/krunner-py-words/settings.ini`, y `settings_dialog.py` es la ventana que los cambia. `install.py` escribe los tres archivos que necesitan KRunner, D-Bus y el menú; `uninstall.py` los quita.

La decisión principal fue no duplicar el diccionario: el runner importa py-words desde su carpeta (o, con el paquete, desde `/usr/share/py-words`) y le pregunta lo mismo que su ventana, con los ajustes de py-words. Solo el prefijo, la lengua de los significados, la lengua de la interfaz y el número de resultados son propios del runner. D-Bus arranca el runner la primera vez que KRunner lo necesita, y este queda corriendo con el diccionario en memoria.

Cada resultado es una entrada: la forma de diccionario como título y, debajo, el significado y las formas. Como KRunner muestra una sola línea salvo en los resultados de varias líneas, que admiten texto con estilo, el runner usa estos últimos, con el texto escapado.

## Implementación

Está escrito en Python 3.14 o posterior, con dbus-python y PyGObject para D-Bus y Tkinter para la ventana de ajustes. El runner tiene unas 820 líneas de Python; con las pruebas y las herramientas de publicación, unas 3.200.

### Paquete y publicación

`packaging/build-rpm.sh` hace el RPM desde la carpeta y lo firma con la clave del autor, fijada en el guion. `tools/release.py` publica una versión: corre las pruebas, hace el RPM firmado y un ZIP del código, firma cada archivo (`ARCHIVO.asc`, `SHA256SUMS` y su firma) y comprueba cada firma solo con la clave pública que se publica (`tools/sign_release.py`). Manda luego el RPM fuente a Copr y espera su compilación; si falla, no se publica nada. Después vienen la etiqueta firmada, la subida y la versión en GitHub, y el depósito en Zenodo.

### Zenodo

`tools/zenodo.py` reúne el árbol de la etiqueta, firmado, con `SHA256SUMS` y la clave pública, lo sube como versión nueva del depósito y lo publica. La descripción es el README de la etiqueta pasado a HTML. Los campos que la API de depósitos no recibe (lenguas, derechos, repositorio, lenguaje, estado) se completan con la API de registros. El token se lee del llavero del escritorio.

## Validación

Hay 38 pruebas en `tests/`, con unittest. Revisan los resultados (una palabra latina, una desconocida, una grafía cercana, una palabra hacia el latín, el límite de resultados), los ajustes (el prefijo, la lengua de la interfaz, valores equivocados, que los resultados los sigan, que la ventana esté traducida), las firmas de una versión (todo firmado y comprobado, otra clave rechazada, archivos que faltan), lo que queda en `dist/` y el depósito para Zenodo (el árbol de la etiqueta, sus firmas, los metadatos, la primera subida y las siguientes, la publicación, el token, el README en HTML), con un Zenodo simulado y una clave hecha para las pruebas. `tools/test.py` las corre a la vez, cada archivo en un proceso propio, en unos seis segundos; el `%check` del RPM busca además *amicorum* con el py-words instalado.

Se comprobó también a mano: el runner respondió por D-Bus como le pregunta KRunner y se usó en KRunner mismo, y el RPM se instaló desde Copr.

## Plataforma

Funciona en Linux con KDE Plasma 6, cuyo KRunner admite runners por D-Bus; se usa en Fedora 45, y Copr lo compila para Fedora 44, 45 y rawhide. Necesita Python 3.14 o posterior, py-words (su paquete, del proyecto nivaca/py-words de Copr, o una carpeta con su código), python3-dbus y python3-gobject, y python3-tkinter para la ventana de ajustes. El diccionario no necesita internet; solo la acción «Open online» abre una página web.

## Ambiente

Fue desarrollado en Fedora con KDE Plasma 6 y Python 3.14 y 3.15. El código está en GitHub (https://github.com/nivaca/krunner-py-words), donde se publican las versiones: el RPM firmado, un ZIP del código, las firmas, `SHA256SUMS` y la clave pública. El RPM se compila en Copr (nivaca/krunner-py-words), y cada versión desde la 1.1.3 se guarda en Zenodo (DOI 10.5281/zenodo.24737576). Se instala con `sudo dnf copr enable nivaca/krunner-py-words` y `sudo dnf install krunner-py-words`, o, desde el código, con `python3 install.py [--py-words CARPETA]`, que escribe el complemento de KRunner, el servicio `io.github.nivaca.PyWordsKRunner` de D-Bus y la entrada del menú, y reinicia KRunner; `python3 uninstall.py` los quita. Los ajustes viven en `~/.config/krunner-py-words/settings.ini`. Las pruebas se corren con `python3 tools/test.py`.
