# Checklist de fundação

O que um projeto de software decide e prepara antes das funcionalidades, independente de stack e
de escala. Cada item diz o que é a fundação, quando está pronta, de quais itens depende e em que
situações costuma não se aplicar. Os itens estão em ordem de dependência: o que vem antes
aparece antes.

## Repositório e processo

### licenca — Licença

**Fundação:** licença explícita no repositório, escolhida pelo dono. Sem ela, ninguém tem
permissão de usar o código.

**Pronto quando:** o arquivo de licença está na raiz e a plataforma do repositório a reconhece.

**Depende de:** nenhum

**Costuma não se aplicar quando:** o código é privado e de uso exclusivo do dono ou da
organização, sem distribuição.

### editorconfig — Convenções de editor

**Fundação:** convenções básicas iguais para qualquer editor: codificação, fim de linha, newline
final e indentação por tipo de arquivo, coerentes com os formatters.

**Pronto quando:** o arquivo de convenções existe na raiz e formatar o repositório inteiro não
gera diff.

**Depende de:** nenhum

**Costuma não se aplicar quando:** sempre se aplica

### definicoes — Especificação do produto

**Fundação:** uma pasta de definições é a especificação do projeto: glossário, regras de negócio
(RN), requisitos funcionais (RF) e não funcionais (RNF), em itens numerados e estáveis; número
removido não se reaproveita. O código e os testes implementam as definições, nunca o contrário.
Só o dono muda uma definição; mudança de comportamento definido começa por propor o texto novo e
entra com código e testes no mesmo PR.

**Pronto quando:** a pasta existe com glossário, RN, RF e RNF iniciais aprovados pelo dono, e uma
regra escrita diz que toda issue e todo PR citam os itens que implementam, mudam ou tocam, ou
dizem que nenhum se aplica e por quê.

**Depende de:** nenhum

**Costuma não se aplicar quando:** sempre se aplica

### padrao-agents — Instruções para agentes no padrão AGENTS

**Fundação:** instruções, documentação e ferramentas para agentes de IA vivem no padrão AGENTS:
`AGENTS.md` na raiz como índice (onde cada coisa vive e as regras gerais) e `.agents/` com rules e
skills. Harnesses com formato próprio consomem por symlink (`.claude/<pasta>` → `.agents/<pasta>`)
ou por adaptação mínima que aponta para a fonte canônica. Regras gerais: cada informação tem uma
fonte canônica e os outros lugares linkam para ela; trabalho a fazer vive no rastreador de issues,
nunca em arquivos do repositório; o repo guarda só conteúdo estável (sem histórico de discussão,
estado atual ou informação de validade curta); o contexto sempre carregado só recebe linha que
muda o que o agente faz numa situação que se repete; código e documentação divergentes se
resolvem investigando a intenção; agentes nunca usam o ambiente de produção.

**Pronto quando:** `AGENTS.md` aponta para as fontes canônicas (README, fluxo de desenvolvimento,
definições, estratégia de testes), `.agents/rules/` tem as regras de definições, conteúdo estável
e contexto sempre carregado, e os harnesses usados leem tudo isso pelos symlinks.

**Depende de:** definicoes

**Costuma não se aplicar quando:** ninguém usa agentes de IA no projeto.

### fluxo-de-desenvolvimento — Fluxo da issue ao merge

**Fundação:** fluxo documentado, para pessoas e agentes, de pegar uma issue até o merge: formulário
de issue com O que, Definições e Pronto quando; critério para separar em sub-issues (entregas
independentes que dariam PRs revisáveis sozinhos); o que ler antes de codar; escopo limitado à
issue, com melhoria vizinha virando issue nova; spec e plano de trabalho maior como comentários
na issue; padrão de branch e de commit; portão local antes do PR; template de PR com Definições
obrigatória; ajustes de revisão como remendos fundidos ao commit que corrigem; histórico linear;
merge feito só pelo dono.

**Pronto quando:** alguém sem contexto vai de uma issue ao PR seguindo só o guia de contribuição,
uma issue nova exige o campo Definições e um PR novo abre com o template.

**Depende de:** definicoes

**Costuma não se aplicar quando:** sempre se aplica

### execucao-de-issue-por-agentes — Skill de execução de issue

**Fundação:** uma skill que leva o agente do início de uma issue ao PR pronto, apontando para o
fluxo de desenvolvimento e acrescentando só o que é próprio de agente: cópia de trabalho isolada
por issue, itens de definição registrados antes de codar, reavaliar se a issue deve ser separada,
escolhas com alternativa levadas ao dono uma por vez, portão local, acompanhamento dos checks sem
polling, apontamentos da revisão automática atendidos e nova revisão pedida pelo próprio agente até
o veredito favorável, limite de rodadas de correção e de revisão, nunca fazer merge e limpeza
disparada pelo próprio merge.

**Pronto quando:** um agente, recebendo só o número de uma issue, segue o fluxo até o PR pronto
sem instrução extra e, feito o merge, limpa a cópia de trabalho sem o dono avisar.

**Depende de:** padrao-agents, fluxo-de-desenvolvimento

**Costuma não se aplicar quando:** ninguém usa agentes de IA no projeto.

### estrutura-do-repositorio — Um workspace por componente

**Fundação:** estrutura do repositório com um workspace por componente, cada um com gerenciador de
pacotes, lock e ambiente próprios.

**Pronto quando:** cada componente definido tem sua pasta, seu manifesto e seu lock versionado.

**Depende de:** definicoes

**Costuma não se aplicar quando:** sempre se aplica (projeto de um componente só tem um workspace).

### runtime-e-gerenciador-fixados — Runtime e gerenciador de pacotes fixados

**Fundação:** versão do runtime e do gerenciador de pacotes de cada componente fixada em arquivo
do repositório, lida pelas ferramentas e pelo CI sem ser repetida em outro lugar.

**Pronto quando:** um clone novo, seguindo o README, chega às versões certas e instala as
dependências sem erro.

**Depende de:** estrutura-do-repositorio

**Costuma não se aplicar quando:** sempre se aplica

### esqueleto-dos-componentes — Esqueleto de cada componente

**Fundação:** cada componente inicializado com o framework e as bibliotecas base definidos (por
exemplo, biblioteca de componentes de UI), sem funcionalidade ainda.

**Pronto quando:** cada componente sobe com um comando documentado (a API responde, a interface
mostra uma página com um componente da biblioteca de UI).

**Depende de:** runtime-e-gerenciador-fixados

**Costuma não se aplicar quando:** sempre se aplica

## Qualidade

### qualidade-estatica — Linter, formatter e typechecker estritos

**Fundação:** linter, formatter e typechecker em cada componente, em modo estrito declarado
explicitamente na configuração, sem depender do default da ferramenta. Erro se corrige no código;
nunca se desliga nem se afrouxa regra para passar.

**Pronto quando:** as três verificações rodam sem erro sobre o esqueleto de cada componente, com o
modo estrito escrito na configuração.

**Depende de:** esqueleto-dos-componentes, editorconfig

**Costuma não se aplicar quando:** sempre se aplica (o typechecker não se aplica a linguagem sem
verificação de tipos).

### acessibilidade — Acessibilidade verificada

**Fundação:** acessibilidade da interface verificada automaticamente, junto das outras verificações
estáticas.

**Pronto quando:** as regras de acessibilidade rodam sobre os templates da interface nos hooks e no
CI, e um template inacessível é barrado.

**Depende de:** qualidade-estatica

**Costuma não se aplicar quando:** o projeto não tem interface gráfica.

### git-hooks — Hooks antes do commit

**Fundação:** gerenciador de git hooks versionado que roda as verificações de qualidade antes do
commit, sobre os arquivos staged; o que é lento ou precisa do projeto inteiro fica no portão
local e no CI.

**Pronto quando:** instalar os hooks está no README e um commit com erro de lint ou de formatação
é barrado localmente.

**Depende de:** qualidade-estatica

**Costuma não se aplicar quando:** sempre se aplica

### padrao-de-commits-e-branches — Commits e branches validados

**Fundação:** o padrão de mensagem de commit e de nome de branch do fluxo de desenvolvimento é
validado por hook, em scripts versionados que o CI reaproveita. A plataforma do repositório só
oferece o modo de merge escolhido e apaga a branch no merge.

**Pronto quando:** commit e push de branch fora do padrão são barrados localmente e a plataforma
só oferece o modo de merge escolhido.

**Depende de:** fluxo-de-desenvolvimento, git-hooks

**Costuma não se aplicar quando:** sempre se aplica

## Configuração, ambientes e onboarding

### configuracao-e-segredos — Configuração e segredos

**Fundação:** configuração tipada, carregada de variáveis de ambiente e validada no startup: valor
inválido impede a aplicação de subir. Exemplo versionado com todas as chaves; arquivo real e
segredos fora do repositório. Nenhum valor configurável fixo no código.

**Pronto quando:** a aplicação lê a configuração de um único ponto, falha no startup com valor
inválido, o exemplo está versionado e o arquivo real está ignorado pelo controle de versão.

**Depende de:** esqueleto-dos-componentes

**Costuma não se aplicar quando:** sempre se aplica

### ambiente-de-desenvolvimento — Ambiente de desenvolvimento reprodutível

**Fundação:** ambiente de desenvolvimento local reprodutível, com os serviços de apoio (banco e
outros) isolados da produção: projeto e volumes próprios, porta publicada só em loopback,
credenciais pela configuração e imagens com tag exata. É o ambiente que agentes e experimentos
usam.

**Pronto quando:** um comando documentado sobe os serviços de apoio, acessíveis só pela máquina,
sem compartilhar nada com a produção.

**Depende de:** configuracao-e-segredos

**Costuma não se aplicar quando:** o projeto não tem serviços de apoio.

### comandos-do-projeto — Comandos do dia a dia

**Fundação:** um ponto de entrada único para as tarefas recorrentes (preparar o ambiente, subir,
rodar o portão local, testar, migrar), com os mesmos nomes em todos os componentes. README e
CONTRIBUTING apontam para esses comandos em vez de repetir a sequência.

**Pronto quando:** uma pessoa nova prepara o ambiente e roda o portão local com um comando cada, e
um comando de ajuda lista os disponíveis.

**Depende de:** esqueleto-dos-componentes, qualidade-estatica, ambiente-de-desenvolvimento

**Costuma não se aplicar quando:** sempre se aplica

### readme-e-onboarding — README e onboarding

**Fundação:** README que leva alguém do clone ao projeto rodando, sem conhecimento prévio. Toda
mudança de setup atualiza o README no mesmo PR.

**Pronto quando:** uma pessoa nova, seguindo só o README e os comandos do projeto, sobe todos os
componentes, o ambiente de desenvolvimento e os hooks.

**Depende de:** comandos-do-projeto

**Costuma não se aplicar quando:** sempre se aplica

## Testes

### estrategia-de-testes — Estratégia de testes

**Fundação:** estratégia escrita: o que se testa em cada camada, o que é unitário e o que é
integração, onde roda o banco dos testes (descartável, do mesmo motor da produção, nunca o de
produção), como se simulam serviços externos (dublê programável, nunca o serviço real nem
gravações que possam guardar credenciais), como cada teste cita o item de definição que verifica,
como um teste se escreve para ser lido como frase, e o que não entra na suíte (teste que só prova
que uma alteração foi feita).

**Pronto quando:** o documento de estratégia existe, o índice de instruções aponta para ele e as
definições de ambiente permitem o banco descartável nos testes.

**Depende de:** definicoes

**Costuma não se aplicar quando:** sempre se aplica

### test-runners — Test runners e E2E

**Fundação:** test runner configurado em cada componente e testes ponta a ponta quando há
interface, conforme a estratégia: relatório legível, marcação do item de definição validada,
dependências descartáveis subindo para a execução e um script que lista os itens de definição sem
teste (só informa). O portão local roda os testes.

**Pronto quando:** cada runner roda local, um teste de fumaça passa em cada componente, um teste
E2E roda com navegador, backend e banco descartável e falha quando o fluxo quebra, e o script
lista os itens sem teste.

**Depende de:** estrategia-de-testes, esqueleto-dos-componentes

**Costuma não se aplicar quando:** sempre se aplica (o E2E não se aplica sem interface).

## CI e governança

### ci — Integração contínua

**Fundação:** CI que roda no PR as mesmas verificações dos hooks e do portão local, mais os testes,
sem repetir na branch principal o que já passou no PR. As verificações de um componente ficam numa
execução só, disparada só quando ele muda, com o resultado de cada uma visível mesmo se outra falhar
e as versões de runtime lidas do repositório. O CI também barra issue e PR sem a seção de definições
e nunca toca o ambiente de produção.

**Pronto quando:** um PR que mexe num componente roda uma execução só para ele, que fica vermelha se
qualquer verificação falhar e mostra o resultado de todas; o merge não dispara as verificações de
novo; e um PR sem Definições é barrado.

**Depende de:** qualidade-estatica, test-runners, padrao-de-commits-e-branches

**Costuma não se aplicar quando:** sempre se aplica

### protecao-da-branch-principal — Identidade de agentes e proteção da branch

**Fundação:** automações e agentes agem na plataforma com identidade própria (conta de bot ou
app), nunca com a do dono, e sem permissão de merge. A branch principal exige PR atualizado com ela,
checks verdes e aprovação do dono do código; a pasta de definições tem o dono como responsável
obrigatório.

**Pronto quando:** um PR de agente sai com a identidade própria, o dono consegue aprová-lo, e a
branch principal recusa merge sem aprovação, com check vermelho ou de branch desatualizada.

**Depende de:** padrao-agents, definicoes, ci

**Costuma não se aplicar quando:** sem agentes nem automações que abram PR, a identidade própria
não se aplica; a proteção da branch sempre se aplica.

### revisao-automatica — Revisão automática de PR

**Fundação:** todo PR recebe uma revisão automática por IA contra as regras, o fluxo e as
definições do projeto, com apontamentos na linha e um veredito no fim. A revisão não bloqueia o
merge e não altera arquivos. A credencial do revisor fica nos segredos da plataforma, gravada
pelo dono, nunca passando por um agente.

**Pronto quando:** um PR aberto recebe os apontamentos e o comentário de veredito, e o dono
e o agente que executa a issue conseguem pedir uma nova revisão.

**Depende de:** ci, definicoes, padrao-agents

**Costuma não se aplicar quando:** não há conta ou orçamento para o revisor de IA.

## Banco de dados

### banco-de-dados — Banco, acesso e migrações

**Fundação:** banco escolhido, com versão e tag exatas fixadas; acesso pela aplicação; migrações
versionadas desde a primeira versão do esquema; datas e horas gravadas em UTC, com o fuso local só
na exibição; bancos de desenvolvimento e de produção separados.

**Pronto quando:** a migração inicial aplica contra o banco do ambiente de desenvolvimento, com a
conexão montada pela configuração.

**Depende de:** ambiente-de-desenvolvimento, configuracao-e-segredos

**Costuma não se aplicar quando:** o projeto não guarda estado.

### cliente-do-banco — Ponto único de acesso ao banco

**Fundação:** um ponto único de acesso ao banco: conexão compartilhada criada uma vez, uma sessão
por unidade de trabalho com commit no sucesso e rollback no erro, parâmetros fora dos logs e das
mensagens de erro, e fechamento junto com a aplicação.

**Pronto quando:** uma rota que usa a sessão consulta o banco, e uma escrita seguida de exceção na
mesma unidade de trabalho não fica gravada.

**Depende de:** banco-de-dados

**Costuma não se aplicar quando:** o projeto não guarda estado.

## Aplicação

### logs — Logs

**Fundação:** logs na saída padrão, configurados uma vez no startup, com nível pela configuração,
uma linha por requisição (método, rota, status, duração), rotação por tamanho e dados sensíveis
(senhas, tokens) nunca no log.

**Pronto quando:** uma requisição gera a linha de log esperada, mudar o nível na configuração muda
a saída sem mudar código, e a rotação está configurada onde os logs são guardados.

**Depende de:** configuracao-e-segredos

**Costuma não se aplicar quando:** sempre se aplica

### tratamento-de-erros — Tratamento de erros

**Fundação:** um formato único de erro na API, com mensagem legível e sem dado sensível, e um
tratamento global: exceção não tratada vira resposta padrão de erro interno e vai para o log com o
stack trace. A interface mostra ao usuário a mensagem de erro recebida.

**Pronto quando:** uma rota que lança exceção responde no formato padrão com o stack trace no log,
e uma chamada que falha mostra a mensagem na interface.

**Depende de:** logs

**Costuma não se aplicar quando:** sempre se aplica

### tarefas-em-segundo-plano — Tarefas em segundo plano

**Fundação:** tarefas em segundo plano (agendador ou fila) com ciclo de vida junto da aplicação:
sobem e param com ela e falham de forma visível. Entra com a primeira tarefa que precisa dela,
não antes.

**Pronto quando:** a primeira tarefa roda no agendador, sobe e para junto da aplicação, e a falha
dela aparece no log.

**Depende de:** logs

**Costuma não se aplicar quando:** não há trabalho periódico nem assíncrono.

### contrato-tipado-da-api — Contrato tipado entre backend e frontend

**Fundação:** tipos do cliente gerados da especificação da API, para backend e frontend não
divergirem.

**Pronto quando:** o cliente é gerado por um comando, e uma mudança incompatível na API quebra o
typecheck do frontend.

**Depende de:** esqueleto-dos-componentes, qualidade-estatica

**Costuma não se aplicar quando:** não há backend e frontend separados, ou a API é pequena o
bastante para tipos escritos à mão.

## Empacotamento e produção

### empacotamento-e-producao — Imagens e ambiente de produção

**Fundação:** cada componente empacotado em imagem própria, com imagens base e versões fixadas
exatamente, usuário sem privilégio e dependências só de produção. A orquestração de produção é
separada da de desenvolvimento (projeto e volumes próprios), com health check e reinício
automático em cada serviço, dependências esperando o serviço saudável, migrações aplicadas ao
subir, rotação de logs e exposição mínima: só o proxy publica porta, os demais ficam na rede
interna.

**Pronto quando:** com a produção de pé, todos os serviços ficam saudáveis, o proxy entrega a
aplicação e nenhum outro serviço publica porta. Agentes verificam só a configuração, sem subir a
produção.

**Depende de:** banco-de-dados, configuracao-e-segredos, logs

**Costuma não se aplicar quando:** o entregável não é um serviço (biblioteca, CLI, app
distribuído por loja).

### infraestrutura-e-hospedagem — Infraestrutura e hospedagem

**Fundação:** onde a produção roda: provedor, infraestrutura como código, domínio e TLS.

**Pronto quando:** a infraestrutura sobe a partir do código versionado e a aplicação responde no
domínio com TLS válido.

**Depende de:** empacotamento-e-producao

**Costuma não se aplicar quando:** a aplicação roda só na máquina do dono, sem acesso externo.

### ambientes-intermediarios — Staging e homologação

**Fundação:** ambientes intermediários entre desenvolvimento e produção, com a mesma configuração
da produção e dados próprios.

**Pronto quando:** uma versão sobe no ambiente intermediário pelo mesmo procedimento da produção
antes de chegar a ela.

**Depende de:** empacotamento-e-producao, infraestrutura-e-hospedagem

**Costuma não se aplicar quando:** há um usuário só, ou o custo de um erro em produção é baixo.

## Observabilidade

### status-e-health-check — Status e health check

**Fundação:** health check da aplicação e das dependências, consultável por máquina (sucesso ou
indisponível, no formato padrão de erro) e visível para pessoas numa página de status. O health
check da orquestração usa essa rota.

**Pronto quando:** com tudo de pé, a página mostra as dependências no ar e o serviço fica saudável;
com o banco parado, a página mostra o banco fora e o serviço fica não saudável.

**Depende de:** cliente-do-banco, tratamento-de-erros, empacotamento-e-producao

**Costuma não se aplicar quando:** sempre se aplica

### metricas-tracing-e-alertas — Métricas, tracing e alertas

**Fundação:** métricas, tracing distribuído e alertas que avisam antes do usuário.

**Pronto quando:** as métricas principais aparecem num painel, uma requisição é rastreável entre
serviços e um alerta dispara numa falha simulada.

**Depende de:** logs, status-e-health-check

**Costuma não se aplicar quando:** ferramenta local ou de poucos usuários, em que status e logs
bastam.

## Operação

### release-e-deploy — Release e atualização da produção

**Fundação:** como uma versão é marcada (versionamento semântico em tags na branch principal) e
como chega à produção, por procedimento documentado do dono. Agentes não executam o
procedimento.

**Pronto quando:** o README descreve como marcar uma versão e atualizar a produção, e a primeira
tag existe.

**Depende de:** empacotamento-e-producao

**Costuma não se aplicar quando:** sempre se aplica

### backup-e-restauracao — Backup e restauração

**Fundação:** backup do banco de produção por comando documentado ou automático, guardado fora do
volume do banco, com restauração testada no ambiente de desenvolvimento.

**Pronto quando:** um backup feito pelo procedimento, restaurado num banco vazio do ambiente de
desenvolvimento, devolve os mesmos dados.

**Depende de:** banco-de-dados, empacotamento-e-producao

**Costuma não se aplicar quando:** o banco não guarda dado que não possa ser reconstruído de outra
fonte.

### runbook-e-incidentes — Runbook e incidentes

**Fundação:** runbook e processo de incidentes: diagnóstico, escalonamento e post-mortem.

**Pronto quando:** o runbook cobre as falhas conhecidas e o processo diz quem é acionado e onde
fica o post-mortem.

**Depende de:** status-e-health-check, logs

**Costuma não se aplicar quando:** ferramenta local de um usuário, em que status e logs bastam para
diagnosticar.

## Segurança

### autenticacao — Autenticação e autorização

**Fundação:** autenticação e autorização dos usuários.

**Pronto quando:** rota protegida recusa acesso sem credencial ou sem permissão, e os testes cobrem
os dois casos.

**Depende de:** esqueleto-dos-componentes, configuracao-e-segredos

**Costuma não se aplicar quando:** o acesso fica restrito à máquina ou à rede de um único usuário.

### vulnerabilidades-e-segredos — Varredura de vulnerabilidades e segredos

**Fundação:** alertas de vulnerabilidade nas dependências e varredura de segredos no código: no
hook antes do commit e no CI sobre o histórico, com o check obrigatório para o merge.

**Pronto quando:** os alertas de vulnerabilidade estão ativos, o hook barra um segredo staged e o
check de segredos roda nos PRs.

**Depende de:** git-hooks, ci

**Costuma não se aplicar quando:** sempre se aplica

### rate-limit-cache-e-cdn — Rate limiting, cache e CDN

**Fundação:** limite de requisições, cache HTTP e CDN para o tráfego público.

**Pronto quando:** excesso de requisições recebe recusa, respostas cacheáveis trazem os cabeçalhos
de cache e os arquivos estáticos saem da CDN.

**Depende de:** empacotamento-e-producao, infraestrutura-e-hospedagem

**Costuma não se aplicar quando:** acesso só local ou de poucos usuários conhecidos.

### privacidade-e-dados-pessoais — Privacidade e dados pessoais

**Fundação:** tratamento de dados pessoais conforme a lei aplicável: base legal, retenção, exclusão
e exportação a pedido do titular.

**Pronto quando:** os dados pessoais estão mapeados, a retenção está definida e exclusão e
exportação de um titular funcionam, inclusive nos backups.

**Depende de:** banco-de-dados, backup-e-restauracao

**Costuma não se aplicar quando:** não há dados pessoais de terceiros; os dados ficam só com o
próprio dono.

## Manutenção

### atualizacao-de-dependencias — Atualização de dependências

**Fundação:** atualização automática das dependências de todos os ecossistemas (pacotes, imagens,
ações do CI), agrupada por ecossistema e com frequência fixa para não virar ruído. Imagens mantêm a
tag exata; atualização de versão principal que muda o que as definições fixam passa pela definição
antes; versão principal que quebra o portão fica ignorada até as dependências a suportarem.

**Pronto quando:** a automação abre PRs agrupados para cada ecossistema, e eles passam pelo mesmo
CI.

**Depende de:** runtime-e-gerenciador-fixados, ci

**Costuma não se aplicar quando:** sempre se aplica

## Produto

### internacionalizacao — Internacionalização

**Fundação:** internacionalização da interface e das mensagens.

**Pronto quando:** os textos saem de arquivos de tradução, e trocar o idioma muda a interface e as
mensagens de erro.

**Depende de:** esqueleto-dos-componentes, tratamento-de-erros

**Costuma não se aplicar quando:** o produto atende um só idioma.

### feature-flags — Feature flags

**Fundação:** ligar e desligar funcionalidades sem deploy.

**Pronto quando:** uma funcionalidade atrás de flag liga e desliga sem nova versão.

**Depende de:** configuracao-e-segredos

**Costuma não se aplicar quando:** há um usuário só ou o deploy é simples, de modo que ligar uma
funcionalidade é subir a versão.

### analytics-de-produto — Analytics de produto

**Fundação:** analytics de produto: eventos de uso e funis.

**Pronto quando:** os eventos principais são registrados e um funil aparece no painel, respeitando
a política de privacidade.

**Depende de:** privacidade-e-dados-pessoais

**Costuma não se aplicar quando:** há um usuário só.
