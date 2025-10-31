import pytest
import loader


def test_arquivoNaoExiste() -> None:
    with pytest.raises(ValueError, match="Erro: Arquivo não encontrado."):
        loader.validaCaminhoArquivo("/teste/arquivo.txt")


def test_caminhoEDiretorio() -> None:
    with pytest.raises(ValueError, match="Erro: O argumento enviado é um diretório"):
        loader.validaCaminhoApenasDiretorio("/bin/")


def test_validaExtensaoCSV() -> None:
    assert loader.validar_extensao("/bin/arquivo.csv") == True


def test_validaExtensaoJSONL() -> None:
    assert loader.validar_extensao("/bin/arquivo.jsonl") == True


def test_validaExtensaoNAOjsonl() -> None:
    assert loader.validar_extensao("/bin/arquivo.txt") == False


def test_validaExtensaoNAOcsv() -> None:
    assert loader.validar_extensao("/bin/arquivo.txt") == False


def test_cargaArquivoVazio() -> None:
    with pytest.raises(ValueError, match="Erro: Arquivo vazio"):
        loader.validaArquivoVazio("/nfs/homes/digomes-/semana-1/rush-2/arquivovazio.jsonl")
