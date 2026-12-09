# Definições

`docs/definicoes/` é a especificação do {{PROJETO}}. O código e os testes implementam as definições,
nunca o contrário.

- **Só o dono muda uma definição.** Nunca altere `docs/definicoes/` sem que o dono peça ou aprove a
  proposta exata.
- **Antes de qualquer mudança no repo, encontre as definições dela.** Vale para código,
  configuração, documentação e ferramentas: identifique os itens (RN, RF, RNF) que a mudança
  implementa, muda ou toca.
- **Se a mudança alteraria um comportamento definido, pare.** Proponha a mudança na definição
  (item, texto atual, texto novo e por quê) e espere a aprovação. Aprovada, mude definição, código
  e testes juntos, no mesmo PR.
- **Pedido que contradiz uma definição:** aponte a contradição e o item. Não escolha um lado.
- **Comportamento novo sem definição:** proponha o item novo antes de implementar.
- **Issue e PR citam os itens** que implementam, mudam ou tocam. Quando nenhum se aplica, dizem
  isso e por quê; nunca omitem.
