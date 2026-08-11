"""CLI principal para consulta de CEPs com cache em SQLite."""
import argparse
import sys
from typing import Optional

from cep_service import buscar_e_salvar_cep, validar_cep
from database import get_connection, listar_enderecos


def formatar_endereco(endereco: dict) -> str:
    """Formata endereço para exibição amigável."""
    partes = []
    if endereco.get("rua"):
        partes.append(f"Rua: {endereco['rua']}")
    if endereco.get("bairro"):
        partes.append(f"Bairro: {endereco['bairro']}")
    if endereco.get("cidade") and endereco.get("uf"):
        partes.append(f"Cidade: {endereco['cidade']}/{endereco['uf']}")
    elif endereco.get("cidade"):
        partes.append(f"Cidade: {endereco['cidade']}")
    elif endereco.get("uf"):
        partes.append(f"UF: {endereco['uf']}")
    return " | ".join(partes) if partes else "Endereço sem detalhes"


def consultar_cep(cep: str) -> int:
    """Consulta um único CEP e exibe resultado. Retorna exit code."""
    if not validar_cep(cep):
        print(f"❌ CEP inválido: '{cep}'. Use 8 dígitos (ex: 65683000 ou 65683-000).")
        return 1

    print(f"🔍 Consultando CEP {cep}...")
    endereco = buscar_e_salvar_cep(cep)

    if endereco:
        print(f"✅ CEP {endereco['cep']} encontrado:")
        print(f"   {formatar_endereco(endereco)}")
        return 0
    else:
        print(f"❌ CEP {cep} não encontrado ou erro na consulta.")
        return 1


def modo_interativo() -> int:
    """Loop interativo para consultar múltiplos CEPs."""
    print("📍 Modo interativo — Digite CEPs (Enter vazio para sair)")
    print("   Exemplos: 65683000 | 65683-000 | 01001000\n")

    while True:
        try:
            cep = input("CEP> ").strip()
            if not cep:
                print("👋 Saindo...")
                break
            consultar_cep(cep)
            print()  # linha em branco entre consultas
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Saindo...")
            break
    return 0


def listar_salvos(uf: Optional[str] = None) -> int:
    """Lista endereços salvos no banco, opcionalmente filtrados por UF."""
    with get_connection() as conn:
        enderecos = listar_enderecos(conn, uf)

    if not enderecos:
        filtro = f" para UF {uf.upper()}" if uf else ""
        print(f"📭 Nenhum endereço salvo{filtro}.")
        return 0

    filtro = f" (UF: {uf.upper()})" if uf else ""
    print(f"📋 Endereços salvos{filtro} ({len(enderecos)}):\n")
    for i, end in enumerate(enderecos, 1):
        print(f"  {i}. CEP {end['cep']} — {formatar_endereco(end)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Consulta CEP via ViaCEP com cache em SQLite",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python main.py 65683000           # Consulta um CEP
  python main.py 65683-000          # Com hífen também funciona
  python main.py --interativo       # Modo interativo (múltiplos CEPs)
  python main.py --listar           # Lista todos os CEPs salvos
  python main.py --listar --uf MA   # Lista apenas CEPs do Maranhão
        """,
    )
    parser.add_argument("cep", nargs="?", help="CEP para consultar (8 dígitos)")
    parser.add_argument(
        "-i", "--interativo", action="store_true", help="Modo interativo"
    )
    parser.add_argument(
        "-l", "--listar", action="store_true", help="Listar CEPs salvos no banco"
    )
    parser.add_argument(
        "--uf", help="Filtrar por UF (ex: MA, SP, RJ) — usar com --listar"
    )

    args = parser.parse_args()

    # Modo interativo
    if args.interativo:
        return modo_interativo()

    # Listar salvos
    if args.listar:
        return listar_salvos(args.uf)

    # Consulta única
    if args.cep:
        return consultar_cep(args.cep)

    # Sem argumentos -> ajuda
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())