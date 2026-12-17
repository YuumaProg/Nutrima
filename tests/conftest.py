import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@pytest.fixture
def base_temp(tmp_path, monkeypatch):
    """Base vide pour chaque test : SQLite, ou PostgreSQL si TEST_DATABASE_URL est définie.

    Attention : TEST_DATABASE_URL doit viser une base jetable, ses tables sont supprimées.
    """
    from nutrima import db

    url = os.environ.get("TEST_DATABASE_URL")
    if url:
        monkeypatch.setenv("DATABASE_URL", url)
        with db.connexion() as con:
            con.execute("DROP TABLE IF EXISTS tentatives, assis, repas, activites, poids, profils, users")
        db.init_db()
        return db
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("NUTRIMA_DB", str(tmp_path / "test.db"))
    db.init_db()
    return db
