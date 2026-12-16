"""Integração com a API do Claude para ajudar no estudo de japonês."""

import json
import os
from dataclasses import dataclass

from anthropic import Anthropic

MODELO_PADRAO = os.getenv("NIHONGO_MODELO", "claude-haiku-5-5")

SISTEMA = (
    "Você é um professor de japonês paciente que ensina falantes de português "
    "do Brasil no nível iniciante. Explique de forma curta e clara, sempre com "
    "a leitura em romaji, e destaque as partículas (は, が, を, に, で, の...)."
)


@dataclass
class Correcao:
    correta: bool
    frase_corrigida: str
    explicacao: str


class AssistenteJapones:
    def __init__(self, cliente: Anthropic | None = None, modelo: str = MODELO_PADRAO):
        # A chave vem da variável de ambiente ANTHROPIC_API_KEY, nunca do código.
        self.cliente = cliente or Anthropic()
        self.modelo = modelo

    def _perguntar(self, mensagem: str, max_tokens: int = 800) -> str:
        resposta = self.cliente.messages.create(
            model=self.modelo,
            max_tokens=max_tokens,
            system=SISTEMA,
            messages=[{"role": "user", "content": mensagem}],
        )
        return "".join(bloco.text for bloco in resposta.content if bloco.type == "text")

    def explicar_frase(self, frase: str) -> str:
        """Quebra uma frase em japonês em partes e explica a gramática."""
        return self._perguntar(
            f"Explique a frase abaixo parte por parte: leitura, tradução e "
            f"a função de cada partícula.\n\nFrase: {frase}"
        )

    def corrigir_frase(self, frase: str) -> Correcao:
        """Corrige uma frase escrita pelo aluno e devolve o resultado estruturado."""
        texto = self._perguntar(
            "Corrija a frase em japonês abaixo, escrita por um aluno iniciante. "
            "Responda SOMENTE com um JSON no formato "
            '{"correta": true/false, "frase_corrigida": "...", "explicacao": "..."}.'
            f"\n\nFrase do aluno: {frase}",
            max_tokens=500,
        )
        return interpretar_correcao(texto)

    def gerar_exercicios(self, tema: str, quantidade: int = 3) -> str:
        """Cria exercícios curtos sobre um tema de gramática."""
        return self._perguntar(
            f"Crie {quantidade} exercícios curtos de completar a lacuna sobre "
            f"'{tema}'. Coloque as respostas no final, separadas dos exercícios."
        )


def interpretar_correcao(texto: str) -> Correcao:
    """Lê o JSON devolvido pela IA, tolerando texto extra ao redor dele."""
    inicio, fim = texto.find("{"), texto.rfind("}")
    if inicio == -1 or fim == -1:
        raise ValueError("A resposta da IA não veio em JSON")
    dados = json.loads(texto[inicio : fim + 1])
    return Correcao(
        correta=bool(dados["correta"]),
        frase_corrigida=str(dados["frase_corrigida"]),
        explicacao=str(dados["explicacao"]),
    )
