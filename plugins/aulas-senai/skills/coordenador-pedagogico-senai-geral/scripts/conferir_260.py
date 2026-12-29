"""Gera e confere o registro estrutural das 260 perguntas de uma versão."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path


FONTE = Path(__file__).resolve().parents[1] / "references" / "perguntas-260.md"
CABECALHO = ["uc", "versao", "id", "pergunta", "estado", "evidencia", "responsavel"]


def banco():
    """Valida a sequência e os enunciados antes de criar um arquivo."""
    linhas = re.findall(r"^(\d+)\. (.+)$", FONTE.read_text(encoding="utf-8-sig"), re.M)
    if ([n for n, _ in linhas] != [str(i) for i in range(1, 261)]
            or any(not pergunta.endswith("?") for _, pergunta in linhas)
            or len({pergunta.casefold() for _, pergunta in linhas}) != 260):
        raise ValueError("A fonte precisa de 260 perguntas distintas, de 1 a 260, em ordem.")
    return linhas


def versao(arquivo):
    resumo = hashlib.sha256()
    with arquivo.open("rb") as leitura:
        for bloco in iter(lambda: leitura.read(1024 * 1024), b""):
            resumo.update(bloco)
        if not leitura.tell():
            raise ValueError("O arquivo da aula está vazio.")
    return resumo.hexdigest()


def conferir(caminho, linhas):
    falhas = []
    vistos = set()
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        tabela = csv.reader(arquivo, delimiter=";", strict=True)
        if next(tabela, None) != CABECALHO:
            raise ValueError("Cabeçalho inválido.")
        for esperado in linhas:
            item = next(tabela, None)
            if item is None:
                raise ValueError("Faltam linhas. São necessárias as 260 perguntas.")
            numero = esperado[2]
            if len(item) != len(CABECALHO) or item[:4] != esperado:
                falhas.append(numero + " identificação, versão, ordem ou enunciado")
                continue
            estado, evidencia, responsavel = (v.strip() for v in item[4:])
            chave = " ".join(evidencia.casefold().split())
            if estado not in ("A", "NA"):
                falhas.append(numero + " pendente ou precisa de correção")
            elif not responsavel or len(chave) < 12 or chave in vistos:
                falhas.append(numero + " falta responsável ou evidência específica")
            vistos.add(chave)
        if next(tabela, None) is not None:
            raise ValueError("Há linhas excedentes. São necessárias as 260 perguntas.")
    if falhas:
        raise ValueError(f"{len(falhas)} pendência(s). " + ", ".join(falhas[:20]))


def executar():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modo", choices=["criar", "verificar"])
    parser.add_argument("uc", help="Identificação da oferta, turma, UC e aula")
    parser.add_argument("arquivo", type=Path, help="Apresentação ou pacote completo da versão")
    parser.add_argument("csv", type=Path, help="CSV de revisão separado por ponto e vírgula")
    args = parser.parse_args()
    uc = args.uc.strip()
    if not uc or uc[0] in "=+-@" or any(ord(c) < 32 for c in uc):
        raise ValueError("Use uma identificação textual em uma única linha.")
    resumo = versao(args.arquivo)
    linhas = [[uc, resumo, n, pergunta] for n, pergunta in banco()]
    if args.modo == "criar":
        with args.csv.open("x", encoding="utf-8-sig", newline="") as arquivo:
            tabela = csv.writer(arquivo, delimiter=";")
            tabela.writerow(CABECALHO)
            tabela.writerows(linha + ["P", "", ""] for linha in linhas)
        print("Criadas 260 linhas pendentes, sem parecer.")
    else:
        conferir(args.csv, linhas)
        print(uc, resumo[:12], "260 registros completos. Ainda é necessário julgar o mérito e obter o aceite.")


if __name__ == "__main__":
    try:
        executar()
    except (OSError, ValueError, csv.Error) as erro:
        sys.exit(str(erro))
