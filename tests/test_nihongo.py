from types import SimpleNamespace

import pytest

import katakana
from assistente import AssistenteJapones, interpretar_correcao


class ClienteFalso:
    """Imita o cliente da Anthropic para testar sem gastar chamadas na API."""

    def __init__(self, texto: str):
        self.texto = texto
        self.ultima_chamada = None
        self.messages = self

    def create(self, **kwargs):
        self.ultima_chamada = kwargs
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=self.texto)])


def test_conferir_katakana_ignora_maiusculas_e_espacos():
    assert katakana.conferir("シ", " SHI ")
    assert not katakana.conferir("シ", "tsu")


def test_sorteio_nao_repete_caracteres():
    sorteados = katakana.sortear(20, semente=42)
    assert len(sorteados) == len(set(sorteados)) == 20


def test_interpretar_correcao_com_texto_ao_redor():
    texto = 'Aqui está: {"correta": false, "frase_corrigida": "わたしは学生です", "explicacao": "Use は."}'
    correcao = interpretar_correcao(texto)
    assert correcao.correta is False
    assert correcao.frase_corrigida == "わたしは学生です"


def test_interpretar_correcao_sem_json_gera_erro():
    with pytest.raises(ValueError):
        interpretar_correcao("não sei")


def test_explicar_frase_envia_frase_e_instrucoes_ao_modelo():
    cliente = ClienteFalso("explicação")
    assistente = AssistenteJapones(cliente=cliente, modelo="modelo-teste")

    assert assistente.explicar_frase("猫が好きです") == "explicação"
    chamada = cliente.ultima_chamada
    assert chamada["model"] == "modelo-teste"
    assert "猫が好きです" in chamada["messages"][0]["content"]
    assert "partículas" in chamada["system"]
