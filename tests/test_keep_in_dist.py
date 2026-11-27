"""Pruebas de tools/release.py --keep-in-dist: dist/ guarda el .tar.gz del
código más reciente, en lugar de los viejos, junto al RPM."""

import importlib.util
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_release():
    spec = importlib.util.spec_from_file_location(
        "release", os.path.join(ROOT, "tools", "release.py"))
    release = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(release)
    return release


class KeepInDistTests(unittest.TestCase):

    def test_newest_tarball_replaces_older(self):
        """dist/ keeps the newest source tarball; the RPM there stays."""
        release = load_release()
        with tempfile.TemporaryDirectory() as tmp:
            for made, _ in release.kept():
                os.makedirs(os.path.join(tmp, os.path.dirname(made)), exist_ok=True)
                with open(os.path.join(tmp, made), "w") as f:
                    f.write("new")
            dist = os.path.join(tmp, "dist")
            os.mkdir(dist)
            for name in ("krunner-py-words-0.0.1-source.tar.gz",
                         "krunner-py-words-0.0.1-1.fc45.noarch.rpm"):
                with open(os.path.join(dist, name), "w") as f:
                    f.write("old")
            self.assertEqual(release.keep_in_dist(tmp), 0)
            self.assertEqual(sorted(os.listdir(dist)), sorted([
                "krunner-py-words-0.0.1-1.fc45.noarch.rpm",
                f"krunner-py-words-{release.VERSION}-source.tar.gz"]))

    def test_missing_tarball(self):
        """Without the tarball it fails, and dist/ is left as it was."""
        release = load_release()
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(release.keep_in_dist(tmp), 1)


if __name__ == "__main__":
    unittest.main()
