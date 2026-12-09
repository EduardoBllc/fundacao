# Contribuindo com o {{PROJETO}}

O caminho de uma mudança, da issue ao merge. Vale para pessoas e agentes de IA. Como preparar o
ambiente está no [README](README.md).

## Fluxo

### 1. A issue

Todo trabalho nasce numa issue, criada pelo formulário: **O que**, **Definições** e **Pronto
quando**. Em **Definições** vão os itens de [docs/definicoes/](docs/definicoes/) que a issue
implementa, muda ou toca, ou "nenhum" e por quê ([regra](.agents/rules/definicoes.md)).

**Quando separar em sub-issues:** a issue junta entregas independentes, que dariam PRs revisáveis
sozinhos. Vale ao criar a issue e ao executá-la. A issue original vira mãe, com o design num
comentário, e as sub-issues ficam ligadas a ela.

### 2. Pegar a issue

Atribua-se a issue e comente que vai executá-la e o que fará, em uma linha.

### 3. Antes de codar

Leia a issue, as definições que a mudança implementa, muda ou toca e o código relacionado. Se a
mudança alteraria uma definição, pare e proponha a mudança na definição primeiro
([regra](.agents/rules/definicoes.md)).

O limite é o escopo da issue. Melhoria vizinha vira issue nova, não entra no PR.

Em trabalho maior, a spec e o plano ficam em comentários na issue, nunca em arquivo no repo.

### 4. Branch

A partir da `main`, com o nome `<número da issue>-<tema>`: o tema em minúsculas, sem acento,
palavras separadas por hífen. O pre-push barra nome fora do padrão.

```sh
git fetch origin
git switch -c 12-padrao-de-commits origin/main
```

### 5. Commits

```
tipo(escopo): descrição

Corpo opcional: o porquê, quando não for óbvio.
```

| Tipo | Para |
| --- | --- |
| `feat` | funcionalidade ou capacidade nova |
| `fix` | correção de defeito |
| `refactor` | mudança de código sem mudar comportamento |
| `test` | testes |
| `docs` | documentação |
| `style` | formatação, sem mudança de lógica |
| `build` | dependências e ferramentas de build |
| `ci` | GitHub Actions e verificações automáticas |
| `chore` | manutenção que não cabe nos outros |

O escopo é opcional e, quando existe, é um dos listados em `ESCOPOS` no
[verificar_commit.sh](.github/scripts/verificar_commit.sh).
A descrição é em português, em minúscula (salvo nome próprio ou identificador) e sem ponto final.
O commit-msg barra tipo, escopo ou formato fora do padrão e ponto final; idioma e caixa ficam com
quem escreve.

Cada commit é uma mudança lógica que se sustenta sozinha: o merge é por rebase, então cada commit
da branch entra na `main` como está. Remendo de um commit anterior vai como `fixup` e é fundido
antes do PR:

```sh
git commit --fixup <commit>
git fetch origin
git rebase -i --autosquash origin/main
```

### 6. Portão local

Antes do PR, tudo verde:

{{PORTAO_LOCAL}}

### 7. Pull request

O corpo segue o [template](.github/pull_request_template.md): `Closes #N` (ou `Parte de #N`),
**Definições**, a mudança de definição quando houver, o que muda e como foi verificado. Um check
barra o merge se **Definições** estiver vazia. O título segue o formato do commit.

### 8. Revisão

Ajuste pedido na revisão vai como `fixup` do commit que ele corrige, fundido com
`rebase --autosquash` e enviado com `git push --force-with-lease`. Responda na thread o que mudou,
ou por que não mudou, e resolva-a.

Sugestão aceita pela interface do GitHub vira commit na branch: edite a mensagem para o padrão
antes de confirmar.

### 9. Merge e depois

O merge é do dono do repo, sempre por rebase. O GitHub apaga a branch remota no merge; apague a
local e a worktree, se usou uma. Quando a última sub-issue de uma issue mãe fecha, feche a mãe.
