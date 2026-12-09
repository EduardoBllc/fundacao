# {{PROJETO}} — instruções para agentes

Este arquivo é índice: diz onde cada coisa vive e as regras que valem para todo o repo. O
conteúdo está nas fontes abaixo, não aqui.

## Onde cada coisa vive

| Conteúdo | Fonte canônica |
| --- | --- |
| Instruções para agentes (índice e regras gerais) | este `AGENTS.md` |
| Ferramentas de agentes (skills, rules, comandos) | `.agents/` |
| Rules (regras que todo agente segue) | [.agents/rules/](.agents/rules/) |
| Skills | [.agents/skills/](.agents/skills/) |
| O que o {{PROJETO}} é | [README.md](README.md) |
| Fluxo de desenvolvimento (da issue ao merge) | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Definições (glossário, RN, RF, RNF) | [docs/definicoes/](docs/definicoes/) |
| Trabalho a fazer, pendências e dívidas | issues e milestones do GitHub, nunca arquivos do repo |

## Regras

- **Padrão AGENTS.** Instruções, documentação e ferramentas para agentes de IA vivem no padrão
  AGENTS (`AGENTS.md`, `.agents/`). Harnesses com formato próprio consomem por symlink
  (`.claude/<pasta>` → `.agents/<pasta>`) ou, quando o formato exige,
  por uma adaptação mínima que aponta para a fonte canônica. Nenhum conteúdo nasce no formato de um
  harness.
- **Executar ou criar issue:** siga a skill
  [executar-issue](.agents/skills/executar-issue/SKILL.md), do início ao PR pronto.
- **Ambiente de produção:** agente nunca usa; onde rodar testes, migrações e experimentos está nos
  [requisitos não funcionais](docs/definicoes/requisitos-nao-funcionais.md).
- **Não duplicar.** Cada informação tem uma fonte canônica; os outros lugares linkam para ela.
- **Idioma:** documentação em português com acento; identificadores em português sem acento;
  comentários com acento liberado.
- **Código e doc divergem?** Investigue a intenção (histórico, issue) e corrija o que estiver
  errado, sem escolher um lado por reflexo.
