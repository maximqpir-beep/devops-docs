# devops-docs

Практическая работа №9: Pylint, MkDocs, GitHub Actions и GitHub Pages.

```bash
python -m pip install -r requirements-dev.txt
python -m pylint src/status.py --score=no
mkdocs build --strict --site-dir site
```

Исходники сайта — в docs/. Сборка site/ исключена из Git.
