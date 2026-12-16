"""Nihongo AI: assistente de estudo de japonês no terminal."""

import katakana
from assistente import AssistenteJapones

MENU = """
=== Nihongo AI ===
1) Explicar uma frase em japonês
2) Corrigir uma frase que eu escrevi
3) Gerar exercícios sobre um tema
4) Quiz de katakana (offline)
0) Sair
"""


def quiz_katakana() -> None:
    acertos = 0
    perguntas = katakana.sortear(10)
    for caractere in perguntas:
        resposta = input(f"Como se lê {caractere}? ")
        if katakana.conferir(caractere, resposta):
            acertos += 1
            print("Certo!")
        else:
            print(f"Errado, é '{katakana.KATAKANA[caractere]}'.")
    print(f"\nVocê acertou {acertos} de {len(perguntas)}.")


def main() -> None:
    assistente = None
    while True:
        print(MENU)
        opcao = input("Escolha: ").strip()

        if opcao == "0":
            print("またね! (mata ne)")
            break
        if opcao == "4":
            quiz_katakana()
            continue
        if opcao not in {"1", "2", "3"}:
            print("Opção inválida.")
            continue

        assistente = assistente or AssistenteJapones()
        try:
            if opcao == "1":
                print(assistente.explicar_frase(input("Frase: ")))
            elif opcao == "2":
                correcao = assistente.corrigir_frase(input("Sua frase: "))
                status = "Está correta!" if correcao.correta else "Precisa de ajuste."
                print(f"{status}\nVersão corrigida: {correcao.frase_corrigida}")
                print(correcao.explicacao)
            else:
                print(assistente.gerar_exercicios(input("Tema (ex.: partícula に): ")))
        except Exception as erro:  # erro de rede, chave inválida, resposta fora do formato
            print(f"Não consegui falar com a IA: {erro}")


if __name__ == "__main__":
    main()
