# 🥗 Nutrima

**Bouger plus, mieux manger, à tout âge.** Nutrima est une application web (Streamlit) de suivi de l'activité
physique, de la sédentarité et de l'alimentation, avec un score santé et des conseils adaptés à l'âge
(enfants, adultes, seniors). Projet GEII lié à l'**ODD 3 : bonne santé et bien-être**.

## Fonctionnalités

- **Comptes** : identifiant et mot de passe (haché avec bcrypt), chaque compte ne voit que ses données.
- **Profil sauvegardé** : date de naissance (l'âge se met à jour tout seul), taille, objectif et suivi du poids.
- **Activité** : 22 activités avec leurs valeurs MET, temps assis du jour.
- **Alimentation** : plus de 3 300 aliments de la **table Ciqual 2025 (ANSES)**, recherche sans accents,
  aliments récents, saisie manuelle, copie d'un repas d'un autre jour.
- **Aujourd'hui** : score santé sur 100, objectifs sur 7 jours, série de jours, conseils personnalisés
  (activité, renforcement, équilibre, sédentarité, écrans, énergie, fruits et légumes, fibres, sucres, sel,
  protéines…).
- **Tendances** : score, activité, énergie, poids et temps assis sur 7, 30 ou 90 jours.
- **Mes données** : export CSV, changement de mot de passe, effacement du suivi, suppression du compte.

## Installation

Python 3.10 ou plus récent.

```bash
pip install -r requirements.txt
streamlit run app.py
```

L'application s'ouvre sur http://127.0.0.1:8501. Sous Windows, on peut aussi double-cliquer sur
`lancer_nutrima.bat` (fermer la fenêtre arrête le serveur).

Pour la rendre accessible aux autres postes du réseau (et autoriser le port 8501 dans le pare-feu) :

```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

### Compte de démonstration (pour une présentation)

```bash
python scripts/creer_demo.py
```

Crée le compte `demo` / `demo1234` avec 30 jours de données. **Ne pas lancer sur le serveur de production.**

## Mise en ligne (Streamlit Community Cloud + Supabase)

Le disque de Streamlit Cloud est effacé à chaque redémarrage : il faut donc une base en ligne.

1. **Base** : sur [supabase.com](https://supabase.com), créer un projet (région européenne) et garder le mot de
   passe de la base. Cliquer sur **Connect**, choisir **Session pooler** et copier l'adresse `postgresql://...`.
   L'adresse « Direct connection » ne convient pas : elle passe par IPv6.
2. **App** : sur [share.streamlit.io](https://share.streamlit.io), **Create app**, choisir ce dépôt, la branche
   `main` et le fichier `app.py`.
3. **Secret** : dans **Advanced settings → Secrets**, coller l'adresse avec le vrai mot de passe de la base :

   ```toml
   DATABASE_URL = "postgresql://postgres.xxxx:MOT_DE_PASSE@xxxx.pooler.supabase.com:5432/postgres"
   ```

   Cette adresse donne accès à toutes les données : ne jamais la mettre dans le code, sur GitHub ou dans un message.
   Si le mot de passe contient des caractères comme `@`, `/` ou `#`, en choisir un avec seulement lettres et chiffres.
4. **Deploy**. Les tables sont créées toutes seules au premier lancement.

Les comptes en ligne sont séparés de ceux de la base locale.

## Données et sauvegarde

- Si `DATABASE_URL` est définie, les données vont dans cette base PostgreSQL. Sinon, SQLite est utilisé.
- Après 5 mots de passe faux, un compte est bloqué 5 minutes.
- Mot de passe oublié : `python scripts/reinitialiser_mdp.py` (en local, ou avec `DATABASE_URL` définie pour
  la base en ligne).
- La base **SQLite** est dans `data/nutrima.db` par défaut.
  On peut changer son emplacement avec la variable d'environnement `NUTRIMA_DB`.
- La base est exclue de git (`.gitignore`) : elle contient les comptes des utilisateurs.
- **Sauvegarde** : `python scripts/sauvegarder_base.py` fait une copie cohérente de la base (même pendant
  que l'app tourne) dans `../Nutrima_sauvegardes` et garde les 14 dernières. À lancer chaque nuit avec
  une tâche planifiée.
- En production, placer l'application derrière un **reverse proxy HTTPS** (Caddy, nginx) pour que les mots
  de passe ne circulent pas en clair sur le réseau.
- La connexion dure le temps de l'onglet : recharger la page demande de se reconnecter.

## Mettre à jour la base d'aliments

`data/aliments_ciqual.csv` est généré depuis le fichier Excel officiel de Ciqual :

```bash
pip install -r requirements-dev.txt
python scripts/import_ciqual.py "Table Ciqual 2025_FR_2025_11_03.xlsx"
```

Source : ANSES, *Table de composition nutritionnelle des aliments Ciqual 2025*,
[doi:10.57745/RDMHWY](https://doi.org/10.57745/RDMHWY), licence Etalab 2.0.
Les **sucres libres** (repère OMS) ne figurent pas dans Ciqual : le script les estime (voir `sucres_libres()`).

## Organisation du code

```
app.py                 point d'entrée : connexion et navigation
nutrima/
  calculs.py           profil, besoins énergétiques, bilan et score (sans Streamlit, testé)
  conseils.py          conseils personnalisés selon l'âge et le bilan
  referentiels.py      activités (MET), repas, objectifs
  aliments.py          table Ciqual et recherche
  db.py                stockage SQLite ou PostgreSQL
  auth.py              comptes et mots de passe
  ui.py                éléments d'interface partagés
vues/                  une page Streamlit par fichier
scripts/               import Ciqual, compte de démo
tests/                 tests pytest
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Limites

Les résultats sont des estimations fondées sur des valeurs moyennes. Ils **ne remplacent pas l'avis d'un
médecin ou d'un diététicien**.
