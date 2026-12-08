How krunner-py-words was made
=============================

krunner-py-words puts py-words, my Latin dictionary, in KRunner, the
launcher of KDE Plasma 6: one types `pw` and a Latin word, and its entries
appear as one types, with their meaning and their forms; `pw ~e friend`
goes the other way, from English or Spanish to Latin.  Nicolas Vaughan
made it between October and December 2026.  py-words has a window and a
command line, but to look up a single word I wanted neither: KRunner is
always one key away, and a word should be one line in it.  Here I explain
how it was made, in six stages.

krunner-py-words is free software, under the GNU General Public License,
version 3 or later, as py-words.  It is written in Python, which is under
the Python Software Foundation License, and it uses dbus-python (MIT
licence) and PyGObject (LGPL 2.1 or later) to speak with D-Bus, and
Tkinter (part of Python) for its settings window.  The dictionary and its
data are py-words' own; the runner adds none.  No code was copied from
other projects.  [THIRD-PARTY.md](THIRD-PARTY.md) lists what it uses,
with the authors and licences.

Nicolas Vaughan is Associate Professor of Literature at the School of Arts
and Humanities of the Universidad de los Andes, Bogotá, Colombia.

1. A first version
------------------

The first version was written between 26 and 28 October 2026.  KRunner
asks external programs for results through D-Bus, with the interface
`org.kde.krunner1`: it calls Match with each query and Run with the match
chosen.  So the runner is a small Python program that D-Bus starts the
first time KRunner needs it, and that stays running, with py-words loaded:
loading the dictionary takes a moment, and a query must not.

The runner imports py-words from its folder and asks it what its window
would ask, with py-words' own settings (the glosses, the near spellings),
so that the three ways of using the dictionary agree.  Each match is one
entry.  KRunner shows little text, and only a single line unless a match
is "multiline"; a multiline match is styled text, which made it possible
to show the dictionary form in bold, the meaning below it and the forms
(`amīc-ōrum GEN.PL`) in italics, all escaped first.  Enter opens the same
search in the window of py-words.  The word that starts a query was `la`
at first; it became `pw`, which no other runner uses.

2. Settings, in two languages
-----------------------------

By the version 1.1 (11 November) the runner had settings of its own, in
a small Tkinter window: the prefix, the language of the meanings (as in
py-words, or English or Spanish for KRunner only), the language of the
interface, and the number of results.  `pw ?` gives a single match that
opens them, and so does an action of every match, beside "Copy" and
"Open online".  The window and the actions speak English or Spanish, as
py-words does, and the window takes the dark mode and the fonts of
py-words, so that it does not look out of place.

3. A package for Fedora
-----------------------

The same version brought an RPM, built on Copr (`nivaca/krunner-py-words`)
with py-words' own package as a dependency: enabling the one project
enables the other.  The package installs for every user the same three
files that `install.py` writes for one (the plugin for KRunner, the D-Bus
service, the entry of the settings in the menu), and its `%check` loads
the installed runner and looks up *amicorum* with the installed py-words.
The RPM is signed with my key, pinned in `packaging/build-rpm.sh`; a day
later the old key was replaced by a new one (ed25519, valid until 2029),
whose public key goes with the package.

4. Every release signed
-----------------------

In the version 1.1.1 (17 November) the runner began to require Python 3.14
or later, and to say so when it is started with an older one.  The
version 1.1.2 (22 November) signs everything a release publishes: the RPM,
inside and with a detached signature, `SHA256SUMS` and its signature, and
the tag.  `tools/sign_release.py` checks each signature as a user would,
in a keyring of its own that holds only the published public key, and the
release stops if one does not verify.  Its tests sign with a key made for
them, never mine.

5. Zenodo
---------

Between 25 and 26 November each release began to be kept on Zenodo too.
`tools/zenodo.py` collects the tree of the tag, signed, with
`SHA256SUMS` and the public key, checks every signature again, and uploads
it as a new version of the deposit, with the whole README of the tag as
its description (without the line that points to other languages, and
without the screenshots, which Zenodo would not show).  Zenodo's deposit
API does not take some fields (the languages, the copyright, the
repository, the programming language, the development status), so they
go through its records API afterwards.  The token is read from the desktop
keyring, and a release first asks whether there is one, so that it does
not stop at its last step.

6. Copr first, and GitHub alone
-------------------------------

The version 1.1.3 (1 December) changed the order of a release: the source
RPM goes to Copr first, and the release waits for its build, which runs
the tests again on each Fedora; only if it succeeds are the tag, the push
and the release on GitHub made.  Releases are published on GitHub alone.
The tests now run all at once, each file in a process of its own
(`tools/test.py`), and `dist/` keeps only the newest RPM, ZIP and source
tarball, while the rest of a release is made in `build/` and deleted once
published.  On 8 December the licence moved to `LICENSE`, without a
heading that had come from py-words and spoke of WORDS and its data, which
are not in the runner; and the free software it uses got its list.  The
version 1.1.4 published these the same day, with the description
documents, and with tags that carry the address of the signing key as the
tagger's, so that GitHub can show them as verified.

Testing
-------

The program has 38 tests in `tests/`.  They check the matches (a Latin
word, an unknown one, a near spelling, a word to Latin, the number of
results), the settings (the prefix, the language of the interface, wrong
values, that the matches follow them, that the window is translated), the
signatures of a release (every file signed and checked, another key
refused, missing files named), what stays in `dist/`, and the deposit for
Zenodo (the tree of the tag, its signatures, the metadata, the first and
the next uploads, publishing, the token, the README as HTML), with a fake
Zenodo and a key made for the tests.  `tools/test.py` runs them all at
the same time, each file in a process of its own, in about six seconds.

Other things were checked by hand: the runner was asked by D-Bus, as
KRunner asks, and used in KRunner itself; and the RPM was installed from
Copr.
The program has 30 files, around 4,900 lines; 3,200 of them are Python,
820 in the runner itself and the rest in the tests and the release tools.
