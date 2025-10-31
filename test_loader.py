import pytest
import loader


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
