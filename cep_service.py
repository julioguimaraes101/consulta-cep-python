"""Serviço de CEP: validação, normalização e consulta à API ViaCEP."""
import re
import requests
from typing import Optional

from database import get_connection, init_db, salvar_endereco, buscar_por_cep


VIA_CEP_URL = "https://viacep.com.br/ws/{cep}/json/"
TIMEOUT_SEGUNDOS = 5


def normalizar_cep(cep: str) -> str:
    """Remove caracteres não numéricos do CEP. Ex: '65683-000' -> '65683000'."""
    return re.sub(r"\D", "", cep)


def validar_cep(cep: str) -> bool:
    """Verifica se o CEP tem exatamente 8 dígitos numéricos."""
    cep_limpo = normalizar_cep(cep)
    return len(cep_limpo) == 8 and cep_limpo.isdigit()


def buscar_cep_api(cep: str) -> Optional[dict]:
    """
    Consulta a API ViaCEP.
    Retorna dict com chaves: cep, rua, bairro, cidade, uf
    Retorna None se não encontrado ou erro.
    """
    cep_limpo = normalizar_cep(cep)
    url = VIA_CEP_URL.format(cep=cep_limpo)

    try:
        response = requests.get(url, timeout=TIMEOUT_SEGUNDOS)
        response.raise_for_status()
        data = response.json()

        # ViaCEP retorna {"erro": true} quando não encontra
        if data.get("erro"):
            return None

        return {
            "cep": data.get("cep", "").replace("-", ""),
            "rua": data.get("logradouro"),
            "bairro": data.get("bairro"),
            "cidade": data.get("localidade"),
            "uf": data.get("uf"),
        }
    except (requests.RequestException, ValueError):
        # Erro de rede, timeout, JSON inválido, etc.
        return None


def buscar_e_salvar_cep(cep: str, db_path: Optional[str] = None) -> Optional[dict]:
    """
    Orquestra: valida -> busca no cache (DB) -> consulta API -> salva -> retorna.
    Retorna dict do endereço ou None se inválido/não encontrado/erro.
    """
    if not validar_cep(cep):
        return None

    cep_limpo = normalizar_cep(cep)

    # 1. Tenta buscar no banco local (cache)
    with get_connection() as conn:
        endereco_cached = buscar_por_cep(conn, cep_limpo)
        if endereco_cached:
            return endereco_cached

    # 2. Não achou no cache -> consulta API
    endereco_api = buscar_cep_api(cep_limpo)
    if not endereco_api:
        return None

    # 3. Salva no banco para futuras consultas
    with get_connection() as conn:
        salvar_endereco(conn, endereco_api)

    return endereco_api


# Inicializa o banco ao importar o módulo
init_db()