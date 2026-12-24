# -*- coding: utf-8 -*-
"""Где лежат данные: работает и в репо (ba/tools/sim), и в черновике (sim рядом с ba/ и moddb/).
База мода в репо не лежит: укажи папку переменной BA_MODDB (UserData\\MLDatabaseMod\\actual)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
J = os.path.join
def _first(*c): return next((x for x in c if os.path.exists(x)), c[0])
DBDIR = _first(J(HERE, '..', 'db'), J(HERE, '..', 'ba', 'db'))                       # mdb.py
MODDB = os.environ.get('BA_MODDB') or _first(J(HERE, '..', 'moddb'), J(HERE, '..', '..', '..', '..', 'moddb'))
DATA = os.environ.get('BA_DATA') or _first(J(HERE, '..', 'data.json'), J(HERE, '..', 'ba', 'data.json'))   # старые карточки (parse.py)
FACTS = _first(J(HERE, '..', 'src', 'dbfacts.json'), J(HERE, '..', 'ba', 'dbfacts.json'))
DIFF = J(HERE, 'diff.txt')                                                         # комплектации, где оружие на сайте ≠ базе (db/diff.py)
