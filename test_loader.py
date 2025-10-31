import pytest
import loader
import sqlite3


def test_arquivoNaoExiste() -> None:
    with pytest.raises(ValueError, match="Erro: Arquivo não encontrado."):
        loader.validaCaminhoArquivo("/teste/arquivo.txt")


def test_caminhoEDiretorio() -> None:
    with pytest.raises(ValueError, match="Erro: O argumento enviado é um diretório"):
        loader.validaCaminhoApenasDiretorio("/bin/")


def test_validaExtensaoCSV() -> None:
    assert loader.validar_extensao("/bin/arquivo.csv")


def test_validaExtensaoJSONL() -> None:
    assert loader.validar_extensao("/bin/arquivo.jsonl")


def test_validaExtensaoNAOjsonl() -> None:
    assert not loader.validar_extensao("/bin/arquivo.txt")


def test_validaExtensaoNAOcsv() -> None:
    assert not loader.validar_extensao("/bin/arquivo.txt")


def test_cargaArquivoVazio() -> None:
    with pytest.raises(ValueError, match="Erro: Arquivo vazio"):
        loader.validaArquivoVazio(
            "/nfs/homes/digomes-/semana-1/rush-2/arquivovazio.jsonl"
        )


def test_validaCargaSQL() -> None:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE accounts (
        numero TEXT PRIMARY KEY,
        titular TEXT NOT NULL,
        saldo FLOAT,
        limite FLOAT,
        data_abertura TEXT
    )
    """)

    # Inserção
    cursor.execute(
        """
        INSERT INTO accounts (numero, titular, saldo, limite, data_abertura)
        VALUES (?, ?, ?, ?, ?)
    """,
        ("001", "João Silva", 1000.0, 500.0, "2025-10-31"),
    )

    # Validação
    cursor.execute("SELECT * FROM accounts WHERE numero = ?", ("001",))
    resultado = cursor.fetchone()
    assert resultado is not None
    assert resultado[1] == "João Silva"


def test_validainsertDadoDulicadoNaBase() -> None:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE accounts (
        numero TEXT PRIMARY KEY,
        titular TEXT NOT NULL,
        saldo FLOAT,
        limite FLOAT,
        data_abertura TEXT
    )
    """)

    # Inserção original
    cursor.execute(
        """
        INSERT INTO accounts (numero, titular, saldo, limite, data_abertura)
        VALUES (?, ?, ?, ?, ?)
    """,
        ("002", "Maria Souza", 2000.0, 1000.0, "2025-10-30"),
    )

    # Tentativa duplicada com INSERT OR IGNORE
    cursor.execute(
        """
        INSERT OR IGNORE INTO accounts (numero, titular, saldo, limite, data_abertura)
        VALUES (?, ?, ?, ?, ?)
    """,
        ("002", "Maria Souza", 2000.0, 1000.0, "2025-10-30"),
    )

    # Validação
    cursor.execute("SELECT COUNT(*) FROM accounts WHERE numero = ?", ("002",))
    count = cursor.fetchone()[0]
    assert count == 1

    conn.close()
