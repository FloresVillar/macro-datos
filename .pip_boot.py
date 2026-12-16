"""Arranca pip con parches para este entorno.

El sandbox rompe dos cosas de pip:
  1. las carpetas creadas con mode=0o700 (mkdtemp) quedan sin permiso de escritura
  2. los ficheros creados con mode=0o600 (mkstemp) quedan igual

Se reemplazan por versiones con permisos normales.
"""

import os
import random
import string
import sys
import tempfile

_O_BINARY = getattr(os, "O_BINARY", 0)


def _rand(n=10):
    return "".join(random.choices(string.ascii_letters + string.digits, k=n))


def mkdtemp(suffix=None, prefix=None, dir=None):
    base = dir or tempfile.gettempdir()
    for _ in range(500):
        name = (prefix or "tmp") + _rand() + (suffix or "")
        path = os.path.join(base, name)
        try:
            os.mkdir(path)
            return path
        except FileExistsError:
            continue
    raise FileExistsError("no se pudo crear un directorio temporal unico")


def mkstemp(suffix=None, prefix=None, dir=None, text=False):
    base = dir or tempfile.gettempdir()
    flags = os.O_RDWR | os.O_CREAT | os.O_EXCL | _O_BINARY
    for _ in range(500):
        name = (prefix or "tmp") + _rand() + (suffix or "")
        path = os.path.join(base, name)
        try:
            fd = os.open(path, flags, 0o666)
        except FileExistsError:
            continue
        return fd, path
    raise FileExistsError("no se pudo crear un fichero temporal unico")


tempfile.mkdtemp = mkdtemp
tempfile.mkstemp = mkstemp

from pip._internal.cli.main import main as pip_main  # noqa: E402

sys.exit(pip_main(sys.argv[1:]))
