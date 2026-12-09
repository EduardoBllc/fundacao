"""Falha se o corpo em CORPO não tem a seção Definições preenchida."""

import os
import re
import sys

CABECALHO = re.compile(r"^#{2,3}\s+Definições\s*$", re.MULTILINE)
PROXIMO_CABECALHO = re.compile(r"^#{1,6}\s", re.MULTILINE)
COMENTARIO_HTML = re.compile(r"<!--.*?-->", re.DOTALL)
# Texto que o GitHub põe em campo de formulário deixado vazio.
SEM_RESPOSTA = "_No response_"


def secao_preenchida(corpo: str) -> bool:
    inicio = CABECALHO.search(corpo)
    if inicio is None:
        return False
    resto = corpo[inicio.end() :]
    fim = PROXIMO_CABECALHO.search(resto)
    secao = resto[: fim.start()] if fim else resto
    secao = COMENTARIO_HTML.sub("", secao).replace(SEM_RESPOSTA, "")
    return secao.strip() != ""


if __name__ == "__main__":
    if not secao_preenchida(os.environ.get("CORPO", "").replace("\r\n", "\n")):
        print(
            "Falta a seção Definições preenchida: os itens (RN, RF, RNF) implementados, mudados "
            'ou tocados, ou "nenhum" e por quê. Ver .agents/rules/definicoes.md.'
        )
        sys.exit(1)
