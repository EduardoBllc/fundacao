#!/bin/sh
# Valida o nome das branches enviadas. Lê do stdin as linhas do pre-push:
# <ref local> <sha local> <ref remota> <sha remoto>

SHA_NULO='0000000000000000000000000000000000000000'
falhou=0

while read -r _ sha_local ref_remota _; do
  # Remoção de branch: o nome antigo não importa.
  [ "$sha_local" = "$SHA_NULO" ] && continue
  case "$ref_remota" in refs/heads/*) ;; *) continue ;; esac
  branch=${ref_remota#refs/heads/}
  if ! printf '%s\n' "$branch" | grep -qE '^[0-9]+-[a-z0-9]+(-[a-z0-9]+)*$'; then
    echo "Branch fora do padrão: \"$branch\". Formato: <número da issue>-<tema>, ex.: 12-padrao-de-commits" >&2
    falhou=1
  fi
done

exit $falhou
