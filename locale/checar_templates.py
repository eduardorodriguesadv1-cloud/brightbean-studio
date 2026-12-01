"""Carrega cada template pra provar que a marcação de tradução não quebrou a sintaxe.
Uso: .venv/bin/python locale/checar_templates.py templates/calendar templates/approvals"""
import os, sys, pathlib
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")
os.environ.setdefault("DATABASE_URL", "postgres://postgres:postgres@127.0.0.1:5433/brightbean")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import django; django.setup()
from django.template.loader import get_template
raiz = pathlib.Path(__file__).resolve().parent.parent / "templates"
falhas = 0
for alvo in sys.argv[1:] or ["templates"]:
    for f in sorted(pathlib.Path(alvo).rglob("*.html")):
        nome = str(f.resolve().relative_to(raiz)) if str(f.resolve()).startswith(str(raiz)) else None
        if not nome: continue
        try: get_template(nome)
        except Exception as e: falhas += 1; print("QUEBROU", nome, type(e).__name__, e)
print("falhas:", falhas)
sys.exit(1 if falhas else 0)
