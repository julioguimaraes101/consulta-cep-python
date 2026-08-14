from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from cep_service import buscar_e_salvar_cep, validar_cep
from database import (
    get_connection,
    listar_enderecos,
    limpar_historico,
    excluir_cep,
)


app = FastAPI(
    title="API Consulta CEP",
    description="API para consulta de CEPs com persistência em SQLite.",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["GET", "DELETE"],
    allow_headers=["*"],
)


@app.get("/")
def inicio():
    return {
        "status": "online",
        "mensagem": "API Consulta CEP funcionando!"
    }


@app.get("/cep/{cep}")
def consultar_cep(cep: str):
    if not validar_cep(cep):
        raise HTTPException(
            status_code=400,
            detail="CEP inválido. Informe 8 dígitos."
        )

    endereco = buscar_e_salvar_cep(cep)

    if not endereco:
        raise HTTPException(
            status_code=404,
            detail="CEP não encontrado."
        )

    return endereco


@app.get("/historico")
def historico():
    with get_connection() as conn:
        enderecos = listar_enderecos(conn)

    return enderecos


@app.delete("/historico")
def apagar_historico():
    with get_connection() as conn:
        quantidade = limpar_historico(conn)

    return {
        "mensagem": "Histórico apagado com sucesso.",
        "registros_removidos": quantidade
    }


@app.delete("/historico/{cep}")
def apagar_cep(cep: str):
    cep_normalizado = cep.replace("-", "").strip()

    if not validar_cep(cep_normalizado):
        raise HTTPException(
            status_code=400,
            detail="CEP inválido."
        )

    with get_connection() as conn:
        removido = excluir_cep(conn, cep_normalizado)

    if not removido:
        raise HTTPException(
            status_code=404,
            detail="CEP não encontrado no histórico."
        )

    return {
        "mensagem": "CEP removido do histórico com sucesso.",
        "cep": cep_normalizado
    }