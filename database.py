"""Camada de dados: SQLite para armazenamento de CEPs."""

import sqlite3
from pathlib import Path
from typing import Optional


DB_PATH = Path(__file__).parent / "ceps.db"


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Retorna conexão SQLite com acesso às colunas por nome."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: Path = DB_PATH) -> None:
    """Cria tabela e índices se não existirem."""
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS enderecos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cep TEXT NOT NULL UNIQUE,
                rua TEXT,
                bairro TEXT,
                cidade TEXT,
                uf TEXT,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_uf ON enderecos(uf)"
        )

        conn.commit()


def salvar_endereco(
    conn: sqlite3.Connection,
    endereco: dict
) -> bool:
    """Insere um endereço no banco e evita CEP duplicado."""
    try:
        conn.execute(
            """
            INSERT INTO enderecos (cep, rua, bairro, cidade, uf)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                endereco["cep"],
                endereco.get("rua"),
                endereco.get("bairro"),
                endereco.get("cidade"),
                endereco.get("uf"),
            ),
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False


def buscar_por_cep(
    conn: sqlite3.Connection,
    cep: str
) -> Optional[dict]:
    """Busca um endereço pelo CEP."""
    row = conn.execute(
        """
        SELECT cep, rua, bairro, cidade, uf
        FROM enderecos
        WHERE cep = ?
        """,
        (cep,),
    ).fetchone()

    return dict(row) if row else None


def listar_enderecos(
    conn: sqlite3.Connection,
    uf: Optional[str] = None
) -> list[dict]:
    """Lista endereços do mais recente para o mais antigo."""

    if uf:
        rows = conn.execute(
            """
            SELECT cep, rua, bairro, cidade, uf
            FROM enderecos
            WHERE uf = ?
            ORDER BY criado_em DESC, id DESC
            """,
            (uf.upper(),),
        ).fetchall()

    else:
        rows = conn.execute(
            """
            SELECT cep, rua, bairro, cidade, uf
            FROM enderecos
            ORDER BY criado_em DESC, id DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def limpar_historico(conn: sqlite3.Connection) -> int:
    """Remove todos os endereços salvos e retorna a quantidade removida."""

    cursor = conn.execute("DELETE FROM enderecos")
    conn.commit()

    return cursor.rowcount

def excluir_cep(conn: sqlite3.Connection, cep: str) -> bool:
    """Remove um único CEP do histórico."""

    cursor = conn.execute(
        "DELETE FROM enderecos WHERE cep = ?",
        (cep,),
    )

    conn.commit()

    return cursor.rowcount > 0