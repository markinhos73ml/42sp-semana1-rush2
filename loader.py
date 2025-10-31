import os
import sys
import sqlite3
import csv
import json


def validaCaminhoArquivo(path: str) -> None:
    try:
        open(path, "r")

        # for line in file:
        #     print(line, end='')
    except FileNotFoundError:
        # print("Erro: Arquivo não encontrado.")
        raise ValueError("Erro: Arquivo não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {type(e).__name__}")
        # print(f"{type(e).__name__}")


def validaCaminhoApenasDiretorio(path: str) -> None:
    try:
        open(path, "r")
    except IsADirectoryError:
        raise ValueError("Erro: O argumento enviado é um diretório")
    except Exception as e:
        print(f"Erro inesperado: {type(e).__name__}")
        # print(f"{type(e).__name__}")


def validar_extensao(path: str) -> bool:
    extensoes_validas = [".csv", ".jsonl"]
    return path.lower().endswith(tuple(extensoes_validas))


def validaArquivoVazio(path: str) -> None:
    if os.path.getsize(path) == 0:
        raise ValueError("Erro: Arquivo vazio")


def cargaArquivoCSV(path: str) -> None:
    conn = sqlite3.connect("rush_2.db")
    cursor = conn.cursor()

    with open("accounts.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # print(
            #     f"{row['numero'], row['titular'], float(row['saldo']), float(row['limite']), row['data_abertura']}"
            # )
            cursor.execute(
                """
                INSERT OR IGNORE INTO accounts (numero, titular, saldo, limite, data_abertura)
                VALUES (?, ?, ?, ?, ?)
            """,
                (
                    row["numero"],
                    row["titular"],
                    float(row["saldo"]),
                    float(row["limite"]),
                    row["data_abertura"],
                ),
            )

    conn.commit()
    conn.close()


def cargaArquivoJSONL(path: str) -> None:
    conn = sqlite3.connect("rush_2.db")
    cursor = conn.cursor()

    with open("accounts.jsonl", "r", encoding="utf-8") as jsonl_file:
        for line in jsonl_file:
            account = json.loads(line)
            cursor.execute(
                """
                INSERT OR IGNORE INTO accounts (numero, titular, saldo, limite, data_abertura)
                VALUES (?, ?, ?, ?, ?)
            """,
                (
                    account["numero"],
                    account["titular"],
                    float(account["saldo"]),
                    float(account["limite"]),
                    account["data_abertura"],
                ),
            )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    try:
        path = sys.argv[1]

        validaCaminhoArquivo(path)
        validaCaminhoApenasDiretorio(path)
        validar_extensao(path)
        validaArquivoVazio(path)

        if path.lower().endswith(tuple([".csv"])):
            cargaArquivoCSV(path)
        else:
            cargaArquivoJSONL(path)
    except Exception as e:
        print(f"{e}")
