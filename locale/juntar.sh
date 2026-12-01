#!/bin/sh
# Junta os fragmentos de tradução num django.po só e compila o .mo.
# Quando dois grupos traduziram o mesmo texto, vale o primeiro na ordem abaixo.
set -e
cd "$(dirname "$0")"
G=/opt/homebrew/bin
ls fragmentos/*.po >/dev/null
$G/msgcat --use-first -o pt_BR/LC_MESSAGES/django.po fragmentos/portal.po fragmentos/calendario.po fragmentos/editor.po fragmentos/composer.po fragmentos/base.po fragmentos/python.po fragmentos/datas.po fragmentos/contas.po 2>/dev/null || \
  $G/msgcat --use-first -o pt_BR/LC_MESSAGES/django.po fragmentos/*.po
$G/msgfmt --check -o pt_BR/LC_MESSAGES/django.mo pt_BR/LC_MESSAGES/django.po
echo "mensagens: $(grep -c '^msgid ' pt_BR/LC_MESSAGES/django.po)"
