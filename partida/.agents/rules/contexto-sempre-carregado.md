# Contexto sempre carregado

Vale para o que todo agente carrega em toda sessão: o `AGENTS.md` e as rules sem escopo de
caminho.

Uma linha só entra se mudar o que o agente faz numa situação que se repete. Não entra:

- **Reação a um erro pontual**: linha escrita para evitar um deslize que acabou de acontecer. Se
  uma regra existente já cobre o caso, a correção é segui-la, não reafirmá-la.
- **O que se deduz** de outra regra, do código ou da configuração.
- **Exceção de um caso só**: vai para onde o caso acontece (comentário, issue, rule com escopo de
  caminho).

Erro que se repete apesar da regra: primeiro deixar a regra mais clara ou trocá-la por verificação
automática (lint, hook, teste). Linha nova é a última opção.
