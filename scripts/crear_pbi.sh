#!/usr/bin/env bash
set -euo pipefail
repo=Oma238/optifiber-ftth-final
modo="${1:---vista-previa}"
if [[ "$modo" != "--crear" && "$modo" != "--vista-previa" ]]; then
  echo "Uso: bash scripts/crear_pbi.sh [--vista-previa|--crear]"
  exit 1
fi
if [[ "$modo" == "--crear" ]]; then
  command -v gh >/dev/null || { echo "Instala GitHub CLI primero."; exit 1; }
  gh auth status
  previo=$(gh issue view 1 -R "$repo" --json title --jq .title)
  if [[ "$previo" == PBI-02:* ]]; then
    echo "Primero corrige el titulo del Issue #1 a PBI-01 para evitar duplicados."
    exit 1
  fi
fi
while IFS=$'\t' read -r n titulo usuario existente; do
  if [[ "$existente" != "0" ]]; then
    echo "PBI-$n: reutilizar Issue #$existente; revisar y vincular manualmente."
    continue
  fi
  if [[ "$modo" == "--vista-previa" ]]; then
    echo "Crear PBI-$n: $titulo (responsable propuesto: $usuario)"
    continue
  fi
  encontrado=$(gh issue list -R "$repo" --state all --limit 1000 --json number,title \
    --jq ".[] | select(.title | startswith(\"PBI-$n:\")) | .number")
  if [[ -n "$encontrado" ]]; then
    echo "PBI-$n ya existe: #$encontrado"
    continue
  fi
  body=$(mktemp)
  sed "s|(diagramas/|(https://raw.githubusercontent.com/$repo/main/docs/pbi/diagramas/|g" "docs/pbi/PBI-$n.md" > "$body"
  printf '\nDocumentación y diagramas: https://github.com/%s/blob/main/docs/pbi/PBI-%s.md\n' "$repo" "$n" >> "$body"
  url=$(gh issue create -R "$repo" --title "PBI-$n: $titulo" --body-file "$body")
  rm -f "$body"
  echo "Creado: $url"
  if ! gh issue edit "$url" --add-assignee "$usuario"; then
    echo "Asignación pendiente: $usuario (revisar acceso al repositorio)."
  fi
done < docs/pbi/issues.tsv
