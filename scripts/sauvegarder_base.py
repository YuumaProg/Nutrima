"""
Sauvegarde la base Nutrima (copie cohérente, même pendant que l'app tourne).

Usage : python scripts/sauvegarder_base.py [dossier_de_sauvegarde] [nombre_a_garder]
Par défaut : ../Nutrima_sauvegardes (à côté du projet), 14 copies conservées.
"""
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nutrima.db import chemin_db, url_postgres  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent


def main() -> int:
    dossier = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE.parent / "Nutrima_sauvegardes"
    garder = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    if url_postgres():
        print("DATABASE_URL est définie : ce script ne sauvegarde que la base SQLite locale.")
        return 1
    source = chemin_db()
    if not source.exists():
        print(f"Aucune base à sauvegarder ({source}).")
        return 1
    dossier.mkdir(parents=True, exist_ok=True)
    cible = dossier / f"nutrima_{datetime.now():%Y-%m-%d_%H%M}.db"
    src = sqlite3.connect(source)
    dst = sqlite3.connect(cible)
    with dst:
        src.backup(dst)  # API de sauvegarde SQLite : copie cohérente même en cours d'écriture
    src.close()
    dst.close()
    copies = sorted(dossier.glob("nutrima_*.db"))
    for ancienne in copies[:-garder]:
        ancienne.unlink()
    print(f"Sauvegarde : {cible} ({min(len(copies), garder)} copie(s) conservée(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
