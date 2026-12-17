"""
Réinitialise le mot de passe d'un compte Nutrima (à lancer sur le serveur, en cas d'oubli).

Usage : python scripts/reinitialiser_mdp.py
Le nouveau mot de passe est tapé de façon masquée et n'est jamais affiché ni enregistré en clair.
"""
import sys
from getpass import getpass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nutrima import auth, db  # noqa: E402


def main() -> int:
    db.init_db()
    nom = input("Identifiant du compte : ").strip()
    u = db.utilisateur_par_nom(nom)
    if u is None:
        print("Aucun compte avec cet identifiant.")
        return 1
    mdp = getpass("Nouveau mot de passe (rien ne s'affiche quand tu tapes) : ")
    conf = getpass("Confirme le nouveau mot de passe : ")
    if mdp != conf:
        print("Les deux mots de passe ne correspondent pas. Rien n'a été changé.")
        return 1
    try:
        auth.valider_mdp(mdp)
    except auth.ErreurAuth as e:
        print(f"{e} Rien n'a été changé.")
        return 1
    db.changer_mot_de_passe(u["id"], auth.hacher(mdp))
    print(f"Mot de passe du compte « {u['username']} » modifié. Tu peux te connecter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
