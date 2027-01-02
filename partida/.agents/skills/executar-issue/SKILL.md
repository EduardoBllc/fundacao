---
name: executar-issue
description: Use ao executar uma issue deste repositório, do início ao PR pronto para o dono. Também ao criar issues ou sub-issues pela CLI.
---

# Executar uma issue

Checklist do agente sobre o [CONTRIBUTING.md](../../../CONTRIBUTING.md), que é a fonte canônica do
fluxo: cada passo aqui aponta para ele e só acrescenta o que é próprio de agente. Nunca use o
ambiente de produção; onde testes, migrações e experimentos rodam está nos
[requisitos não funcionais](../../../docs/definicoes/requisitos-nao-funcionais.md).

## 1. Começar

1. Leia a issue inteira, com os comentários, e a issue mãe, se houver
   (`gh api repos/<dono>/<repo>/issues/<número>/parent`). Se ela depende de outra issue ainda
   aberta, ou não tem **O que**, **Definições** e **Pronto quando**, proponha ao dono o que
   falta (a ordem, ou o corpo no formato do formulário) e espere antes de seguir.
2. Crie uma worktree isolada para a issue: a ferramenta nativa do harness, se houver; senão
   `git worktree add .worktrees/<branch> -b <branch> origin/main`. Nunca trabalhe no checkout
   principal nem na `main`.
3. A branch segue `<número>-<tema>` (CONTRIBUTING, passo 4). Se a ferramenta nativa deu outro
   nome (ex.: `worktree-<nome>`), renomeie com `git branch -m` antes do primeiro commit.
4. Atribua-se a issue e comente que vai executá-la e o que fará, em uma linha (passo 2).

## 2. Antes de codar

1. **Definições.** Leia [docs/definicoes/](../../../docs/definicoes/) e liste os itens que a
   mudança implementa, muda ou toca, ou conclua que nenhum se aplica e por quê
   ([regra](../../rules/definicoes.md)). Se a issue não tem essa lista, comente-a nela antes de
   seguir. Mudança que alteraria uma definição: pare e proponha ao dono.
2. **Separar?** Avalie se a issue junta entregas independentes (CONTRIBUTING, passo 1). Se sim,
   proponha as sub-issues ao dono e espere a resposta. Reavalie quando o design ou o plano
   crescer no meio do trabalho.
3. **Decisões.** Escolha com alternativa real (desvio do texto da issue, ferramenta, estilo,
   mudança em código que já funciona) vai ao dono, uma por vez, antes de implementar. O que não
   muda o resultado, decida e diga o que decidiu.
4. **Escopo.** Melhoria fora da issue vira issue nova; não entra no PR.

## 3. Implementar

1. Commits no padrão (CONTRIBUTING, passo 5). Remendo de commit anterior vai como
   `git commit --fixup <commit>` e é fundido sem editor:
   `GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash origin/main`.
2. Antes do PR, rode o portão local inteiro (passo 6) e confirme a branch arrumada:
   `git log --oneline origin/main..` sem `fixup!` nem commit que não se sustenta sozinho.

## 4. PR

1. Push e PR com o corpo no formato do [template](../../../.github/pull_request_template.md),
   incluindo **Definições**, e título no formato do commit (CONTRIBUTING, passo 7). Não
   espere o dono pedir.
2. Em seguida, deixe em segundo plano a espera pelo merge, uma por PR. O minuto de folga é para o
   GitHub apagar a branch remota e fechar a issue:
   `until s=$(gh pr view <PR> --json state -q .state) && [ "$s" != OPEN ]; do gh event listen --resource <URL do PR> --event com.github.pull_request.state.changed.v1 --timeout 10m; sleep 60; done >/dev/null 2>&1; echo "$s"`.
   Terminou com `MERGED`: siga a seção 6, sem esperar o dono avisar. Com `CLOSED`: relate ao dono e
   não apague nada.
3. Acompanhe os checks em segundo plano, sem polling no turno. Os checks levam alguns segundos para
   aparecer, e o `--watch` termina tanto no verde quanto no vermelho:
   `for i in $(seq 60); do [ -n "$(gh pr checks <PR> --json name -q '.[].name' 2>/dev/null)" ] && break; sleep 5; done; gh pr checks <PR> --watch; gh pr view <PR> --json mergeable,mergeStateStatus`.
   Nenhum check depois disso: o workflow não disparou; relate ao dono.
4. Check vermelho: corrija como `fixup`, faça autosquash e `git push --force-with-lease`, e
   acompanhe de novo. Conflito com a `main`: `git fetch origin`, rebase em `origin/main`, resolva
   e faça o mesmo push.
5. Pare e relate ao dono quando a causa estiver fora do escopo da issue, quando resolver exigir
   uma decisão dele ou depois de 3 rodadas sem ficar verde.
6. **Revisão IA**, se o repo tem o workflow dela: leia o resumo e os apontamentos na linha. Se o
   veredito não for `aprovaria`, atenda cada apontamento como na seção 5 e peça nova revisão, sem
   perguntar ao dono: `gh pr comment <PR> --body "@claude review"`. Em PR aberto pelo bot de agente
   não peça: o push já dispara a revisão. A revisão pedida por comentário não aparece nos checks do
   PR: espere o novo resumo em segundo plano, por até 10 minutos:
   `for i in $(seq 60); do [ "$(gh pr view <PR> --json comments -q '[.comments[].body | select(contains("**Veredito:**"))] | length')" -gt <resumos antes do pedido> ] && break; sleep 10; done`.
   Nenhum resumo novo depois disso: a revisão falhou ou não disparou; relate ao dono.
7. Pare no 3º resumo da Revisão IA, contando o da abertura do PR, ou quando atender um apontamento
   exigir uma decisão do dono. Relate o que ficou pendente.
8. O trabalho só está pronto quando o PR está sem conflito, com os checks verdes e, se há Revisão
   IA, com `**Veredito:** aprovaria` no último resumo. Diga isso ao dono com o link do PR.
9. **Nunca faça merge.** O merge é do dono.

## 5. Revisão

Pedido do dono ou apontamento da Revisão IA no PR: ajuste como `fixup` do commit que ele corrige,
autosquash, `git push --force-with-lease`, responda na thread o que mudou (ou por que não mudou) e
resolva-a (CONTRIBUTING, passo 8). Depois, acompanhe os checks e a Revisão IA como na seção 4.

## 6. Depois do merge

Comece quando a espera da seção 4 terminar com `MERGED` ou quando o dono avisar do merge.

1. Confirme que o conteúdo está na `main`: com rebase merge os SHAs mudam, então compare
   conteúdo (`git fetch origin && git diff origin/main <branch>` vazio), não ancestralidade.
2. Remova a worktree e a branch local. A remota o GitHub apaga no merge. Com mudança
   não commitada na worktree, não force a remoção: relate ao dono.
3. Se era a última sub-issue aberta de uma issue mãe, feche a mãe.

## Criar issue pela CLI

`gh issue create --body` ignora o formulário. Replique os cabeçalhos dele, que a Action
`Definições` verifica:

```
### O que

### Definições

### Pronto quando
```

Milestone igual à da issue de origem. Sub-issue é ligada à mãe:
`gh api -X POST repos/<dono>/<repo>/issues/<mãe>/sub_issues -F sub_issue_id=<id da sub-issue>`,
com o `id` (não o número) de `gh api repos/<dono>/<repo>/issues/<número> -q .id`.
