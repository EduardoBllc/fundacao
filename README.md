# fundacao

Referência de fundação para projetos de software: o que todo projeto precisa decidir antes da
primeira funcionalidade, de qualquer stack ou escala.

- [checklist.md](checklist.md): os itens, cada um com o que é, quando está pronto, do que
  depende e quando costuma não se aplicar.
- [partida/](partida/): arquivos de processo copiados para o projeto novo (instruções para
  agentes no padrão AGENTS, fluxo de contribuição, especificação em `docs/definicoes/`,
  templates de issue e PR, verificação de commits, branches e segredos).
- [skill fundacao](.agents/skills/fundacao/SKILL.md): entrevista o dono pelo checklist, copia os
  arquivos de partida e cria a milestone 0 com as issues no GitHub.

## Instalar a skill

```sh
git clone https://github.com/EduardoBllc/fundacao.git ~/Projetos/fundacao
ln -s ~/Projetos/fundacao/.agents/skills/fundacao ~/.claude/skills/fundacao
```

## Usar

No repo do projeto novo, já com remoto no GitHub, peça ao agente para montar a fundação.

## Licença

[CC0 1.0](LICENSE): domínio público.
