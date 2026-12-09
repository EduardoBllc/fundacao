"""Cria a milestone 0, as issues, as sub-issues e as dependências a partir de um plano em JSON.

Uso: python3 criar_issues.py <plano.json> [--validar]

Plano:
{
  "repo": "dono/repo",
  "issues": [
    {"chave": "api", "titulo": "...", "itens": ["slug-do-checklist"],
     "neste_projeto": "...", "definicoes": "...", "pronto_quando": "...",
     "depende_de": ["chave"], "mae": "chave" | null}
  ]
}
"""

import json
import re
import subprocess
import sys
from pathlib import Path

CHECKLIST = Path(__file__).resolve().parents[3] / "checklist.md"
MILESTONE = "Milestone 0: Fundação"
DESCRICAO = "Estrutura do repo, qualidade, testes, CI e operação. Sem funcionalidade de negócio."
CAMPOS = ("chave", "titulo", "itens", "neste_projeto", "definicoes", "pronto_quando")


def fundacoes(checklist: str) -> dict[str, str]:
    blocos = re.findall(r"^### (\S+) —.*?\n\n\*\*Fundação:\*\* (.*?)\n\n", checklist, re.S | re.M)
    return {slug: " ".join(texto.split()) for slug, texto in blocos}


def validar(plano: dict, textos: dict[str, str]) -> list[str]:
    erros = []
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", plano.get("repo", "")):
        erros.append("repo ausente ou fora do formato dono/repo")
    vistas: set[str] = set()
    for i, issue in enumerate(plano.get("issues", [])):
        nome = issue.get("chave", f"#{i}")
        erros += [f"{nome}: falta {c}" for c in CAMPOS if not issue.get(c)]
        erros += [f"{nome}: item {s} não está no checklist" for s in issue.get("itens", []) if s not in textos]
        # Referência só para trás: a issue citada já existe quando esta é criada.
        refs = issue.get("depende_de", []) + ([issue["mae"]] if issue.get("mae") else [])
        erros += [f"{nome}: {r} não vem antes" for r in refs if r not in vistas]
        if nome in vistas:
            erros.append(f"{nome}: chave repetida")
        vistas.add(nome)
    if not plano.get("issues"):
        erros.append("nenhuma issue")
    return erros


def corpo(issue: dict, textos: dict[str, str]) -> str:
    fundacao = " ".join(textos[s][0].upper() + textos[s][1:] for s in issue["itens"])
    return (
        f"### O que\n\n**Fundação:** {fundacao}\n\n**Neste projeto:** {issue['neste_projeto']}\n\n"
        f"### Definições\n\n{issue['definicoes']}\n\n### Pronto quando\n\n{issue['pronto_quando']}\n"
    )


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout.strip()


def criar(plano: dict, textos: dict[str, str]) -> None:
    repo = plano["repo"]
    gh("api", f"repos/{repo}/milestones", "-f", f"title={MILESTONE}", "-f", f"description={DESCRICAO}")
    criadas: dict[str, tuple[int, str]] = {}
    for issue in plano["issues"]:
        url = gh("issue", "create", "-R", repo, "--milestone", MILESTONE,
                 "--title", issue["titulo"], "--body", corpo(issue, textos))
        numero = int(url.rsplit("/", 1)[1])
        criadas[issue["chave"]] = (numero, gh("api", f"repos/{repo}/issues/{numero}", "--jq", ".id"))
        if issue.get("mae"):
            gh("api", f"repos/{repo}/issues/{criadas[issue['mae']][0]}/sub_issues",
               "-F", f"sub_issue_id={criadas[issue['chave']][1]}")
        for chave in issue.get("depende_de", []):
            gh("api", f"repos/{repo}/issues/{numero}/dependencies/blocked_by",
               "-F", f"issue_id={criadas[chave][1]}")
        print(url)


if __name__ == "__main__":
    plano = json.loads(Path(sys.argv[1]).read_text())
    textos = fundacoes(CHECKLIST.read_text())
    erros = validar(plano, textos)
    if erros:
        sys.exit("\n".join(erros))
    if "--validar" not in sys.argv:
        criar(plano, textos)
