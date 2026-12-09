#!/bin/sh
# Valida o assunto da mensagem de commit no arquivo $1.

TIPOS='feat|fix|refactor|test|docs|style|build|ci|chore'
ESCOPOS='{{ESCOPOS_DE_COMMIT}}'

assunto=$(grep -v '^#' "$1" | grep -m1 -v '^[[:space:]]*$')

case "$assunto" in
  # Remendos do fluxo de revisão; somem no rebase --autosquash.
  'fixup! '* | 'squash! '* | 'amend! '*) exit 0 ;;
esac

if printf '%s\n' "$assunto" | grep -qE "^($TIPOS)(\(($ESCOPOS)\))?: [^ ].*[^.]$"; then
  exit 0
fi

cat >&2 <<EOF
Mensagem de commit fora do padrão: "$assunto"

Formato: tipo(escopo): descrição
  tipo:    ${TIPOS}
  escopo:  opcional, um de ${ESCOPOS}
  descrição em português, sem ponto final
Exemplo: docs: padrão de commits
EOF
exit 1
