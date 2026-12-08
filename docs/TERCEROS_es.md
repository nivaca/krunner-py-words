Software libre que usa krunner-py-words
=======================================

*(English: [THIRD-PARTY.md](THIRD-PARTY.md))*

krunner-py-words es software libre, bajo la Licencia Pública General de
GNU, versión 3 o posterior (GPL-3.0-or-later).  Usa el software libre de
esta lista.  No se copió en él código de ninguno de estos proyectos.  Las
licencias van con sus identificadores SPDX, y todas permiten que las use
un programa bajo la GPL 3.

Bibliotecas
-----------

- **Python** y su biblioteca estándar, con **Tkinter** (para la ventana
  de ajustes) — Python Software Foundation; <https://www.python.org>;
  PSF-2.0.  Tkinter usa **Tcl/Tk** (<https://www.tcl-lang.org>; TCL).
- **dbus-python** — el proyecto D-Bus de freedesktop.org;
  <https://gitlab.freedesktop.org/dbus/dbus-python>; MIT.  Con ella el
  runner habla con KRunner.
- **PyGObject** — el proyecto GNOME;
  <https://gitlab.gnome.org/GNOME/pygobject>; LGPL-2.1-or-later.  Solo se
  usa su ciclo principal de GLib, para D-Bus.

Programas y datos
-----------------

- **py-words** — Nicolas Vaughan; <https://github.com/nivaca/py-words>;
  GPL-3.0-or-later.  El runner lo importa para buscar las palabras.  Su
  diccionario y sus fuentes (WORDS de William Whitaker, Lewis y Short,
  De Miguel y otras) son de py-words, cuyo README les da el crédito; el
  runner no añade datos.  La acción «Open online» abre la búsqueda en el
  sitio de py-words, <https://nicolasvaughan.org/py-words/>.
- **KRunner** — KDE; <https://invent.kde.org/frameworks/krunner>; LGPL.
  El runner implementa la interfaz de D-Bus `org.kde.krunner1` de
  KRunner.
