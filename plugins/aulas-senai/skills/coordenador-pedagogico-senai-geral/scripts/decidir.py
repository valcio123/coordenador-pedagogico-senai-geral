"""Sugere uma ação para um pedido já interpretado. Não grava nem envia dados."""
import argparse
import json
import sys
from pathlib import Path


ESTADOS = ("nova", "planejada", "produzida", "aprovada", "ministrada", "demonstrada", "recuperacao")
INDICADORES = {
    "somente_leitura", "producao_pausada", "evidencia", "prerequisito_pendente",
    "meio_confirmado", "requer_digital", "requer_pratica", "orientacao_imediata",
    "data_ambigua", "substitui_pratica", "fonte_conferida", "conflito",
    "reserva_de_terceiro", "em_edicao", "troca_coordenador", "transferencia_confirmada",
    "substituicao_autorizada", "reserva_conferida", "busca_concluida",
    "expansao_autorizada", "fo_disponivel", "criar_apresentacao",
}


def texto(valor):
    return isinstance(valor, str) and bool(valor.strip())


def decidir(d):
    if not isinstance(d, dict):
        raise ValueError("Forneça um objeto JSON com um único pedido.")
    for campo in INDICADORES.intersection(d):
        if type(d[campo]) is not bool:
            raise ValueError(f"Use true ou false no campo {campo}.")
    papel = d.get("papel")
    pedido = d.get("intencao")
    avisos = []

    def resposta(acao, **dados):
        return dict(acao=acao, observacoes=avisos, **dados)

    if d.get("somente_leitura") or pedido == "consultar" or papel == "continuidade":
        return resposta("leitura")
    if pedido == "revisar_instrucoes":
        return resposta("somente_instrucoes" if papel == "coordenador" else "aguardar_coordenador")
    if d.get("producao_pausada"):
        return resposta("manter_pausa")
    if papel == "revisor":
        return resposta("revisar_sem_editar")
    if papel not in ("coordenador", "autor") or pedido not in (
        "planejar", "preparar", "continuar", "revisar", "recuperar"
    ):
        return resposta("conferir_pedido")

    if not d.get("evidencia") or d.get("prerequisito_pendente"):
        avisos.append("verificar_repertorio")
    if pedido == "recuperar" or d.get("prerequisito_pendente"):
        avisos.append("ensinar_e_reverificar")
    if not d.get("meio_confirmado"):
        avisos.append("prever_alternativa_e_delimitar_evidencia")
        if d.get("requer_digital"):
            avisos.append("execucao_digital_individual_pendente_sem_remarcar")
        elif d.get("requer_pratica"):
            avisos.append("execucao_pratica_individual_pendente_sem_remarcar")
    if pedido == "recuperar" and d.get("orientacao_imediata"):
        return resposta("orientar_sem_editar")
    if d.get("fo_disponivel") is False:
        return resposta("solicitar_anexo_fo")
    if not d.get("fonte_conferida"):
        return resposta("conferir_fontes")
    if papel == "coordenador" and d.get("troca_coordenador") and not d.get("transferencia_confirmada"):
        return resposta("conferir_transferencia_em_leitura")
    if d.get("conflito") or d.get("reserva_de_terceiro") or d.get("em_edicao"):
        return resposta("aguardar_responsavel")
    if d.get("substitui_pratica"):
        avisos.append("registrar_limite_da_evidencia_pratica")
        if not d.get("substituicao_autorizada"):
            return resposta("consultar_instrutor" if papel == "coordenador" else "informar_coordenador")
    if d.get("data_ambigua"):
        return resposta("planejar_com_hipotese" if pedido == "planejar" else "resolver_data")
    if pedido == "planejar":
        return resposta("somente_planejar")
    if (not all(texto(d.get(k)) for k in ("turma", "uc"))
            or not any(texto(d.get(k)) for k in ("curso", "oferta"))):
        return resposta("resolver_identidade")
    aula = d.get("aula")
    if not (texto(aula) or (type(aula) is int and aula > 0)):
        return resposta("resolver_identidade")
    if not d.get("reserva_conferida"):
        return resposta("conferir_reserva")
    if d.get("criar_apresentacao") and not texto(d.get("formato")):
        return resposta("perguntar_slidev_ou_powerpoint")
    if papel == "autor":
        return resposta("somente_atribuicao")
    if not d.get("busca_concluida") or d.get("estado") not in ESTADOS:
        return resposta("conferir_historico")
    chats = d.get("chats", [])
    if (not isinstance(chats, list) or any(not texto(c) for c in chats)
            or len(set(chats)) > 1):
        return resposta("conferir_historico")
    if d["estado"] != "nova" and not texto(d.get("versao")):
        return resposta("conferir_historico")
    if d["estado"] in ("aprovada", "ministrada", "demonstrada", "recuperacao"):
        avisos.append("preservar_versao")
    if chats:
        return resposta("retomar", chat=chats[0])
    if d["estado"] != "nova":
        return resposta("retomar_registro", versao=d["versao"])
    if pedido != "preparar":
        return resposta("localizar_origem_ou_transferir")
    identidade = [d[k].strip() for k in ("curso", "oferta", "turma", "uc") if texto(d.get(k))]
    return resposta("propor_autoria", titulo=" | ".join(identidade + [f"Aula {aula}"]),
                    etapa="completa" if d.get("expansao_autorizada") else "piloto")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path, nargs="?", help="Pedido JSON, ou entrada padrão")
    args = parser.parse_args()
    try:
        raw = args.arquivo.read_bytes() if args.arquivo else sys.stdin.buffer.read()
        resultado = decidir(json.loads(raw.decode("utf-8-sig")))
        sys.stdout.buffer.write((json.dumps(resultado, ensure_ascii=False) + "\n").encode("utf-8"))
    except (OSError, ValueError) as erro:
        sys.exit(str(erro))
