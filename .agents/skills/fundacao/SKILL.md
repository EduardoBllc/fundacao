---
name: fundacao
description: Use ao começar um projeto novo ou ao montar a milestone 0 (fundação) de um repo: entrevista o dono pelo checklist de fundação, copia os arquivos de partida e cria a milestone com as issues no GitHub.
---

# Fundação de um projeto

O conteúdo vive no repo da fundação, não aqui:

- [checklist.md](../../../checklist.md): os itens agnósticos, na ordem das dependências.
- [partida/](../../../partida/): os arquivos de partida, nos caminhos de destino.

Ache a raiz desse repo pelo caminho real desta skill:
`dirname "$(readlink -f <pasta desta skill>/SKILL.md)"`, três níveis acima.

Toda pergunta ao dono é uma por vez, com a ferramenta de pergunta do harness quando houver, e
traz uma opção recomendada.

## 1. Pré-condições

- O diretório atual é o repo do projeto novo, com remoto no GitHub e `gh` autenticado. Se não
  for, pare e diga o que falta.
- Se o repo já tem uma milestone de fundação ou arquivos com o mesmo caminho de `partida/`,
  mostre o que existe e pergunte como seguir antes de qualquer mudança.

## 2. Conhecer o projeto

Pergunte, nesta ordem, pulando o que a conversa já respondeu:

1. Nome do projeto e o que ele é, numa frase.
2. Componentes (ex.: só uma API; API e interface web; CLI) e a stack de cada um.
3. Quem usa e onde roda (só a máquina do dono, rede interna, internet; quantos usuários).
4. Login do dono no GitHub.

## 3. Percorrer o checklist

Para cada item de `checklist.md`, na ordem:

1. **Aplica?** Com o que já se sabe e o campo "Costuma não se aplicar quando", recomende
   aplicar ou não, e pergunte. Item que só depende de itens descartados também se descarta.
   O que não se aplica não gera registro.
2. **Como?** Se aplica, pergunte a decisão deste projeto (ferramenta, formato, onde vive), com
   uma recomendação coerente com a stack e com as decisões anteriores.
3. **Definição?** Decisão que fixa comportamento ou restrição do projeto (stack, ambientes,
   onde agentes rodam testes, exposição de rede, formato de erro) vira item proposto para
   `docs/definicoes/` (RN, RF ou RNF), com o texto exato. Só entra com a aprovação do dono
   ([regra](../../../partida/.agents/rules/definicoes.md)). O item de ambientes é obrigatório:
   o `AGENTS.md` e a skill `executar-issue` de partida apontam para ele.

Guarde as respostas; nada vai para o repo ainda.

## 4. Propor as issues

Monte a lista de issues a partir dos itens que se aplicam e dos componentes do projeto. Os
nomes e a divisão são deste projeto, não do checklist: um item pode virar uma issue, uma mãe
com uma sub-issue por componente, ou entrar numa issue junto com outro item do mesmo tema. A
ordem segue o "Depende de" dos itens.

Mostre ao dono a lista (título, mãe e sub-issues, ordem) e os itens de definição propostos.
Siga só com a aprovação.

## 5. Copiar os arquivos de partida

1. `cp -an <repo da fundação>/partida/. .` (não sobrescreve; conflitos foram resolvidos no
   passo 1).
2. Substitua os placeholders:

   | Placeholder | Valor |
   | --- | --- |
   | `{{PROJETO}}` | nome do projeto |
   | `{{DONO_GITHUB}}` | login do dono, sem `@` |
   | `{{ESCOPOS_DE_COMMIT}}` | componentes separados por `\|`, ex. `api\|web` |
   | `{{PORTAO_LOCAL}}` | bloco `sh` com os comandos de verificação decididos, por componente |

   Ao fim, `grep -rnE '\{\{[A-Z_]+\}\}' .` não encontra nada.
3. Item `revisao-automatica` descartado: apague `.github/workflows/revisao.yml`.
4. Crie o `README.md` se não existir: título e a frase do passo 2.
5. Grave os itens de definição aprovados em `docs/definicoes/`.
6. Commit `chore: arquivos de partida da fundação`. Pergunte antes do push.

## 6. Revisão automática

Só se o item `revisao-automatica` se aplica. Credencial nunca passa pela sessão do agente: não
peça o token, não leia, não grave.

1. Peça ao dono que rode, no terminal dele e fora da sessão:
   `claude setup-token` e depois `gh secret set CLAUDE_CODE_OAUTH_TOKEN`, que pede o valor sem
   ecoar.
2. Confira só o nome com `gh secret list`.
3. Se o projeto tem bot ou app de agente abrindo PRs:
   `gh variable set AGENTE_APP_SLUG --body <slug do app>`.

## 7. Criar a milestone e as issues

1. Monte o plano aprovado no passo 4 num JSON, no formato descrito no topo de
   [criar_issues.py](criar_issues.py): para cada issue, `chave`, `titulo`, `itens` (slugs do
   checklist), `neste_projeto`, `definicoes`, `pronto_quando`, `depende_de` (chaves) e `mae`
   (chave ou `null`). As issues vêm na ordem de criação: dependência e mãe antes de quem as cita.
   `definicoes` traz os itens que a issue implementa, muda ou toca, ou "Nenhum:" e por quê. Issue
   mãe que só agrupa tem "Todas as sub-issues fechadas." em `pronto_quando`.
2. `python3 <pasta desta skill>/criar_issues.py <plano.json> --validar` até não acusar erro.
3. `python3 <pasta desta skill>/criar_issues.py <plano.json>`: cria a milestone `Milestone 0: Fundação`, as issues no
   formato do formulário de partida (a Fundação vem do checklist), liga as sub-issues à mãe e
   marca as dependências como "blocked by".
4. Termine com o link da milestone e a ordem sugerida de execução.
