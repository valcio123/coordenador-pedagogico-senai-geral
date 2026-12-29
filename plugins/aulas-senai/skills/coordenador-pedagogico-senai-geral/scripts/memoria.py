#!/usr/bin/env python3
"""Memória local do instrutor. Entradas textuais e respostas JSON em UTF-8."""
import argparse
import hashlib
import json
import os
import sqlite3
import sys
import unicodedata
from contextlib import closing
from datetime import date
from pathlib import Path

PADRAO = Path.home() / ".senai-geral" / "memoria.sqlite3"
SKILL = Path(__file__).resolve().parents[1]
LIMITE = 64 * 1024 * 1024
ESTADOS = ("planejada", "produzida", "aprovada", "ministrada", "demonstrada", "recuperacao")
MARCA = 0x53474D31
ESQUEMA = (
    """CREATE TABLE arquivo (
        sha256 TEXT PRIMARY KEY, conteudo BLOB NOT NULL)""",
    """CREATE TABLE fo (
        id INTEGER PRIMARY KEY, curso TEXT NOT NULL, turma TEXT NOT NULL,
        uc TEXT NOT NULL, versao TEXT NOT NULL, chave TEXT UNIQUE NOT NULL,
        nome TEXT NOT NULL, sha256 TEXT NOT NULL REFERENCES arquivo,
        resumo TEXT NOT NULL, capacidades TEXT NOT NULL, fonte TEXT NOT NULL,
        criado_utc TEXT DEFAULT CURRENT_TIMESTAMP)""",
    """CREATE TABLE aula (
        id INTEGER PRIMARY KEY, fo INTEGER NOT NULL REFERENCES fo,
        codigo TEXT NOT NULL, data TEXT NOT NULL, estado TEXT NOT NULL,
        resumo TEXT NOT NULL, fonte TEXT NOT NULL, evidencia TEXT NOT NULL,
        proximo TEXT NOT NULL, criado_utc TEXT DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(fo,codigo,data,estado,resumo,fonte,evidencia,proximo))""",
    """CREATE TABLE ligacao (
        id INTEGER PRIMARY KEY, origem INTEGER NOT NULL REFERENCES fo,
        destino INTEGER NOT NULL REFERENCES fo, aula_origem TEXT NOT NULL,
        aula_destino TEXT NOT NULL, motivo TEXT NOT NULL, fonte TEXT NOT NULL,
        criado_utc TEXT DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(origem,destino,aula_origem,aula_destino,motivo,fonte))""",
    "CREATE INDEX por_destino ON ligacao(destino)",
)


def texto(valor):
    limpo = unicodedata.normalize("NFC", valor.strip())
    if not limpo:
        raise argparse.ArgumentTypeError("Informe um texto preenchido.")
    return limpo


def chave(*campos):
    return json.dumps([" ".join(c.casefold().split()) for c in campos])


def destino(caminho):
    caminho = caminho.expanduser().absolute()
    real = caminho.resolve()
    if SKILL in real.parents or real == SKILL or caminho.is_symlink():
        raise ValueError("Escolha um arquivo local fora da skill, sem link simbólico.")
    return caminho


def novo(caminho):
    return os.fdopen(os.open(caminho, os.O_CREAT | os.O_EXCL | os.O_WRONLY |
                             getattr(os, "O_BINARY", 0), 0o600), "wb")


def abrir(caminho, gravar=False):
    modo = "rw" if gravar else "ro"
    return sqlite3.connect(caminho.as_uri() + "?mode=" + modo, uri=True, timeout=8)


def preparar(db, escrita, iniciar):
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA trusted_schema=OFF")
    db.execute("BEGIN IMMEDIATE" if escrita else "BEGIN")
    if iniciar:
        for comando in ESQUEMA:
            db.execute(comando)
        db.execute("PRAGMA application_id=" + str(MARCA))
        db.execute("PRAGMA user_version=1")
    if (db.execute("PRAGMA application_id").fetchone()[0] != MARCA or
            db.execute("PRAGMA user_version").fetchone()[0] != 1):
        raise ValueError("Banco incompatível. Confira o caminho e a versão da skill.")


def obter(db, identificador):
    registro = db.execute("SELECT * FROM fo WHERE id=?", (identificador,)).fetchone()
    if not registro:
        raise ValueError(f"FO {identificador} inexistente. Verifique 'listar'.")
    return {k: registro[k] for k in registro.keys() if k != "chave"}


def listar(db, a):
    campos = ("curso", "turma", "uc")
    linhas = db.execute("SELECT id,curso,turma,uc,versao,nome,sha256,criado_utc FROM fo ORDER BY id DESC")
    return [dict(r) for r in linhas if all(not getattr(a, k) or
            chave(r[k]) == chave(getattr(a, k)) for k in campos)]


def ler_original(a):
    arquivo = a.arquivo.expanduser()
    if not arquivo.is_file() or (a.db.exists() and arquivo.samefile(a.db)):
        raise ValueError("Indique o arquivo original da FO.")
    with arquivo.open("rb") as f:
        dados = f.read(LIMITE + 1)
    if not dados or len(dados) > LIMITE:
        raise ValueError("A FO precisa ter conteúdo e no máximo 64 MiB.")
    return dados


def guardar(db, a):
    digest = hashlib.sha256(a.dados).hexdigest()
    identidade = (a.curso, a.turma, a.uc, a.versao)
    codigo = chave(*identidade)
    anterior = db.execute("SELECT * FROM fo WHERE chave=?", (codigo,)).fetchone()
    metadados = (a.resumo, a.capacidades, a.fonte)
    if anterior:
        if anterior["sha256"] != digest or metadados != tuple(
                anterior[c] for c in ("resumo", "capacidades", "fonte")):
            raise ValueError("Essa versão já existe com outros dados. Consulte-a ou use outra revisão.")
        return {"id": anterior["id"], "sha256": digest, "novo": False}
    db.execute("INSERT OR IGNORE INTO arquivo VALUES(?,?)", (digest, a.dados))
    registro = db.execute("""INSERT INTO fo(curso,turma,uc,versao,chave,nome,sha256,
                          resumo,capacidades,fonte) VALUES(?,?,?,?,?,?,?,?,?,?)""",
                          (*identidade, codigo, a.arquivo.name, digest, *metadados))
    return {"id": registro.lastrowid, "sha256": digest, "novo": True}


def contexto(db, a):
    plano = obter(db, a.id)
    aulas = db.execute("SELECT * FROM aula WHERE fo=? ORDER BY data,id", (a.id,))
    ligacoes = db.execute("""SELECT l.*,o.uc AS uc_origem,o.versao AS versao_origem,
                       d.uc AS uc_destino,d.versao AS versao_destino
                       FROM ligacao l JOIN fo o ON o.id=l.origem JOIN fo d ON d.id=l.destino
                       WHERE l.origem=? OR l.destino=? ORDER BY l.id""", (a.id, a.id))
    return {"fo": plano, "aulas": [dict(r) for r in aulas],
            "ligacoes": [dict(r) for r in ligacoes]}


def codigo_aula(db, plano, codigo):
    """Conserva a grafia inicial e ignora caixa e espaços na identificação."""
    if not codigo:
        return ""
    chave_codigo = "".join(codigo.casefold().split())
    for (existente,) in db.execute("SELECT DISTINCT codigo FROM aula WHERE fo=?", (plano,)):
        if "".join(existente.casefold().split()) == chave_codigo:
            return existente
    return " ".join(codigo.split())


def aula(db, a):
    obter(db, a.id)
    a.codigo = codigo_aula(db, a.id, a.codigo)
    if date.fromisoformat(a.data).isoformat() != a.data:
        raise ValueError("Use data no formato AAAA-MM-DD.")
    if a.estado == "demonstrada" and not a.evidencia:
        raise ValueError("Para aprendizagem demonstrada, informe --evidencia.")
    linha = db.execute("""INSERT OR IGNORE INTO aula
                       (fo,codigo,data,estado,resumo,fonte,evidencia,proximo)
                       VALUES(?,?,?,?,?,?,?,?)""",
                       (a.id, a.codigo, a.data, a.estado, a.resumo, a.fonte,
                        a.evidencia, a.proximo))
    return {"fo": a.id, "codigo": a.codigo, "novo": bool(linha.rowcount)}


def ligar(db, a):
    x, y = obter(db, a.origem), obter(db, a.destino)
    if chave(x["curso"], x["turma"]) != chave(y["curso"], y["turma"]):
        raise ValueError("As duas FOs precisam pertencer ao mesmo curso e turma.")
    a.aula_origem = codigo_aula(db, a.origem, a.aula_origem)
    a.aula_destino = codigo_aula(db, a.destino, a.aula_destino)
    if a.origem == a.destino and (not a.aula_origem or not a.aula_destino or
                                  a.aula_origem == a.aula_destino):
        raise ValueError("Na mesma FO, indique duas aulas distintas.")
    for plano, codigo in ((a.origem, a.aula_origem), (a.destino, a.aula_destino)):
        if codigo and not db.execute("SELECT 1 FROM aula WHERE fo=? AND codigo=?",
                                     (plano, codigo)).fetchone():
            raise ValueError(f"Aula {codigo} não registrada na FO {plano}.")
    linha = db.execute("""INSERT OR IGNORE INTO ligacao
                       (origem,destino,aula_origem,aula_destino,motivo,fonte)
                       VALUES(?,?,?,?,?,?)""",
                       (a.origem, a.destino, a.aula_origem, a.aula_destino, a.motivo, a.fonte))
    return {"origem": a.origem, "destino": a.destino, "novo": bool(linha.rowcount)}


def extrair(db, a):
    plano = obter(db, a.id)
    dados = db.execute("SELECT conteudo FROM arquivo WHERE sha256=?",
                       (plano["sha256"],)).fetchone()
    if not dados or hashlib.sha256(dados[0]).hexdigest() != plano["sha256"]:
        raise ValueError("Arquivo ausente ou alterado no banco. Recupere uma cópia verificada.")
    saida = destino(a.destino)
    with novo(saida) as f:
        f.write(dados[0])
    return {"arquivo": str(saida), "sha256": plano["sha256"]}


def backup(db, a):
    saida = destino(a.destino)
    with novo(saida):
        pass
    with closing(abrir(saida, True)) as copia:
        db.backup(copia)
        if copia.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise ValueError("A cópia falhou na verificação de integridade.")
    return {"backup": str(saida), "integridade": "ok"}


def executar(a):
    a.db = destino(a.db)
    caminho = {"banco": str(a.db)}
    escrita = a.acao in (guardar, aula, ligar)
    if a.acao is guardar:
        a.dados = ler_original(a)
    iniciar = not a.db.exists()
    if iniciar:
        if a.acao is listar:
            return {**caminho, "existe": False, "fos": []}
        if a.acao is not guardar:
            raise ValueError("Banco ausente. Confira o caminho antes de cadastrar a FO.")
        a.db.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with novo(a.db):
            pass
    with closing(abrir(a.db, escrita)) as db, db:
        preparar(db, escrita, iniciar)
        valor = a.acao(db, a)
        if a.acao is listar:
            return {**caminho, "existe": True, "fos": valor}
        return {**caminho, **valor}


def cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", type=Path, default=PADRAO, help="Banco privado do instrutor")
    sub = p.add_subparsers(required=True)

    def comando(fn, ajuda, campos=()):
        c = sub.add_parser(fn.__name__, help=ajuda)
        c.set_defaults(acao=fn)
        for campo in campos:
            c.add_argument("--" + campo, type=texto, required=True)
        return c

    c = comando(listar, "Localizar planos e revisões")
    for campo in ("curso", "turma", "uc"):
        c.add_argument("--" + campo, type=texto)
    c = comando(guardar, "Cadastrar a FO", ("curso", "turma", "uc", "versao",
                                             "resumo", "capacidades", "fonte"))
    c.add_argument("arquivo", type=Path)
    comando(contexto, "Consultar plano, aulas e vínculos").add_argument("id", type=int)
    c = comando(aula, "Acrescentar um evento", ("codigo", "data", "resumo", "fonte"))
    c.add_argument("id", type=int)
    c.add_argument("--estado", required=True, choices=ESTADOS)
    c.add_argument("--evidencia", type=texto, default=None)
    c.add_argument("--proximo", type=texto, default=None)
    c = comando(ligar, "Relacionar planos ou aulas", ("motivo", "fonte"))
    c.add_argument("origem", type=int)
    c.add_argument("destino", type=int)
    c.add_argument("--aula-origem", type=texto)
    c.add_argument("--aula-destino", type=texto)
    c = comando(extrair, "Recuperar o original")
    c.add_argument("id", type=int)
    c.add_argument("destino", type=Path)
    comando(backup, "Copiar a base inteira").add_argument("destino", type=Path)
    a = p.parse_args()
    for campo in ("evidencia", "proximo", "aula_origem", "aula_destino"):
        if getattr(a, campo, "") is None:
            setattr(a, campo, "")
    return a


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(executar(cli()), ensure_ascii=False, indent=2))
    except (OSError, sqlite3.Error, ValueError, OverflowError) as erro:
        print(json.dumps({"erro": str(erro)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
