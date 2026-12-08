Free software used by krunner-py-words
======================================

*(Español: [TERCEROS_es.md](TERCEROS_es.md))*

krunner-py-words is free software, under the GNU General Public License,
version 3 or later (GPL-3.0-or-later).  It uses the free software listed
here.  No code of these projects was copied into it.  Licences are given
as SPDX identifiers.  All of them allow their use by a program under the
GPL 3.

Libraries
---------

- **Python** and its standard library, with **Tkinter** (for the
  settings window) — Python Software Foundation;
  <https://www.python.org>; PSF-2.0.  Tkinter uses **Tcl/Tk**
  (<https://www.tcl-lang.org>; TCL).
- **dbus-python** — the freedesktop.org D-Bus project;
  <https://gitlab.freedesktop.org/dbus/dbus-python>; MIT.  The runner
  speaks with KRunner through it.
- **PyGObject** — the GNOME project;
  <https://gitlab.gnome.org/GNOME/pygobject>; LGPL-2.1-or-later.  Only
  its GLib main loop is used, for D-Bus.

Programs and data
-----------------

- **py-words** — Nicolas Vaughan; <https://github.com/nivaca/py-words>;
  GPL-3.0-or-later.  The runner imports it to look words up.  Its
  dictionary and its sources (William Whitaker's WORDS, Lewis and Short,
  De Miguel and others) are py-words' own, and its README credits them;
  the runner adds no data.  The action "Open online" opens the search on
  py-words' own site, <https://nicolasvaughan.org/py-words/>.
- **KRunner** — KDE; <https://invent.kde.org/frameworks/krunner>; LGPL.
  The runner implements KRunner's D-Bus interface `org.kde.krunner1`.
