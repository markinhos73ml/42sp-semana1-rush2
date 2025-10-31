import sys
import os

def validaCaminhoArquivo(path: str) -> None:
    try:
        open(path,'r')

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
        open(path,'r')
    except IsADirectoryError:
        raise ValueError("Erro: O argumento enviado é um diretório")
    except Exception as e:
        print(f"Erro inesperado: {type(e).__name__}")
        # print(f"{type(e).__name__}")


def validar_extensao(path) -> bool:
    extensoes_validas = ['.csv', '.jsonl']
    return path.lower().endswith(tuple(extensoes_validas))


def cargaArquivo(path: str) -> None:
    if os.path.getsize(path) == 0:
        raise ValueError("Erro: Arquivo vazio")
