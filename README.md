krunner-py-words
================

[py-words](https://github.com/nivaca/py-words), the Latin dictionary, in
KRunner (KDE Plasma 6): type `pw` and a Latin word, and its entries
appear as you type.

    pw amicorum         Latin to the language of the meanings
    pw rem acu tetigisti    a whole line
    pw ~e friend        that language to Latin (also pw ~e love V)

Each match is an entry: its dictionary form as the title, and below it the
meaning and the forms (`amīc-ōrum GEN.PL`).  Enter opens the search in
the window of py-words; the actions copy the results of that entry, open
the search in the dictionary online, and open the settings of the runner.  The results follow the settings of
py-words (the glosses, the near spellings ...), as the window and the
command line do, and a change of settings is seen at the next query.

Settings
--------

In KRunner, `pw ?` (or `pw settings`, `pw ajustes`) gives a single match,
"py-words settings", that opens a small window with the settings of the
runner itself.  So do "py-words in KRunner" in the application menu, the
Settings action of each match, and `python3 settings_dialog.py`:

- the prefix that starts a search (`pw` as usual): a word, without
  spaces;
- the language of the meanings: as in py-words, or English or Spanish
  for KRunner only (`pw ~e WORD` then looks for a word of that language);
- the language of the interface (of this window and of the actions in
  KRunner): as in py-words, or English or Spanish;
- how many results to show, at most (12 as usual).

They are kept in `~/.config/krunner-py-words/settings.ini`, and seen at
the next search.

Installing
----------

On Fedora, the easiest is the package from
[Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/),
which brings py-words (its package, from nivaca/py-words) and the rest
with it, and which `dnf upgrade` keeps up to date:

    $ sudo dnf copr enable nivaca/krunner-py-words
    $ sudo dnf install krunner-py-words
    $ kquitapp6 krunner          # (it starts again when called)

It installs the runner for every user, in `/usr/share/krunner-py-words`,
with the same three files as `install.py` below, in `/usr/share`; it uses
py-words in `/usr/share/py-words`.  If you used `install.py` before, run
`python3 uninstall.py` first, so that your own files do not hide the
package's.  The releases on GitHub also have the RPM, signed,
and its public key (`sudo rpm --import RPM-GPG-KEY-krunner-py-words`, then
`sudo dnf install ./krunner-py-words-*.noarch.rpm`; it needs the py-words
package).  The releases are all signed with the author's key,
fingerprint `8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948`; a copy of the public key is in
`packaging/RPM-GPG-KEY-krunner-py-words`, and `packaging/build-rpm.sh
--sign` signs only with that key.  `packaging/build-rpm.sh` builds it from this folder,
`tools/release.py` publishes a release (a Copr build first, then the signed RPM and a ZIP of the
source on GitHub), and `packaging/COPR.org` tells how; the version is that of
`packaging/krunner-py-words.spec`.

After 1.1.1, a release has these files:

    krunner-py-words-VERSION-1.fc45.noarch.rpm   the package for Fedora, signed
    krunner-py-words-VERSION.zip                 the source, for install.py (after 1.1.2)
    FILE.asc                                     the signature of each file
    SHA256SUMS, SHA256SUMS.asc                   the checksums, and their signature
    RPM-GPG-KEY-krunner-py-words                 the key that signs them all

Every file, and the tag of the version, is signed with the same key.
`tools/release.py` checks each signature with the published key before it
publishes anything.  To check a download, import the key once, then check
the file's signature and its checksum:

    $ gpg --import RPM-GPG-KEY-krunner-py-words
    $ gpg --verify krunner-py-words-VERSION-1.fc45.noarch.rpm.asc krunner-py-words-VERSION-1.fc45.noarch.rpm
    $ gpg --verify SHA256SUMS.asc SHA256SUMS && sha256sum -c --ignore-missing SHA256SUMS

The RPM carries its signature inside too: after `sudo rpm --import
RPM-GPG-KEY-krunner-py-words`, `rpm -K` checks it.  The tag can be checked
in a clone with `git tag -v vVERSION`.

Every release since 1.1.3 is also kept on Zenodo, with the source and the
same signed files:
[10.5281/zenodo.24737576](https://doi.org/10.5281/zenodo.24737576) (this
DOI always leads to the newest version).

From a checkout instead, it needs py-words (by default in the folder `py-words` next to this one),
Python 3.14 or later, and the D-Bus bindings of Python, which Fedora KDE usually has already:

    $ sudo dnf install python3-dbus python3-gobject

Then:

    $ python3 install.py [--py-words FOLDER]

This writes three files, and restarts KRunner:

- `~/.local/share/krunner/dbusplugins/py-words.desktop`: tells KRunner
  about the runner.  KRunner sends it every query; the runner answers only
  those that start with the prefix.
- `~/.local/share/dbus-1/services/io.github.nivaca.PyWordsKRunner.service`:
  lets D-Bus start `krunner_py_words.py` the first time KRunner needs
  it.  It stays running, with the dictionary loaded, so each query is
  quick.
- `~/.local/share/applications/krunner-py-words-settings.desktop`: the
  settings, in the application menu.

`python3 uninstall.py` (or `python3 install.py --uninstall`) removes
them, stops the runner and restarts KRunner; this folder and py-words are
left as they are.  After changing the program
or moving py-words, run `install.py` again (it also stops the running
runner).  The runner can be turned off in System Settings > Search >
KRunner.

How it works
------------

- `krunner_py_words.py`: the D-Bus runner (the interface
  `org.kde.krunner1`: Actions, Match, Run).
- `dictionary.py`: the matches for a query, from py-words; it knows
  nothing of D-Bus.
- `settings_dialog.py`: the settings window; `runner_settings.py`: the
  file that keeps them.
- `install.py`: the three files above; `uninstall.py` removes them.
- `tests/`: `python3 tools/test.py` runs them at once, each test file in
  a process of its own (`-j N` sets how many at a time); `python3 -m
  unittest discover -s tests` runs them one after the other.
  `tools/release.py` runs them first, with `tools/test.py`.

To see what it does, stop it (`python3 -c 'import install;
install.stop_runner()'`) and start it by hand, `python3
krunner_py_words.py`: its errors are written to the terminal.

Licence
-------

GNU General Public License, version 3 or later (see LICENSE), as
py-words.  © 2026 Nicolas Vaughan.  The free software it uses, with its
authors and licences, is listed in
[docs/THIRD-PARTY.md](docs/THIRD-PARTY.md).
