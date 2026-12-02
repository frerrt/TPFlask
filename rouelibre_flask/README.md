# RoueLibre · TP Flask

```bash
python -m venv .venv
source .venv/bin/activate            # Windows : .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python init_db.py                    # crée rouelibre.db (20 stations, 3000 trajets)
flask --app app run --debug          # http://127.0.0.1:5000
pytest                               # dans un 2e terminal (même dossier, venv activé)
```

Fichiers fournis (à ne pas modifier) : `config.py`, `modeles.py`, `db.py`, `outils.py`, `init_db.py`, `tests/`, `static/`.
Fichiers à compléter : `api.py`, `pages.py`, `validation.py`, `app.py`, `templates/`.
Cherchez `TODO` pour trouver ce qu'il reste à faire : `grep -rn TODO .` (Mac/Linux) ou la recherche de VS Code (Ctrl+Maj+F).
