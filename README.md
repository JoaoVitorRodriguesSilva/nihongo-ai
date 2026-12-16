# Nihongo AI 🇯🇵

Assistente de estudo de japonês no terminal, feito em Python com a **API do Claude** (Anthropic).

Criei este projeto para me ajudar a estudar japonês (partículas, gramática básica e katakana) e para praticar a integração de IA generativa em uma aplicação de verdade.

## Funcionalidades

- **Explicar frases:** quebra uma frase em japonês em partes, com leitura em romaji, tradução e a função de cada partícula
- **Corrigir frases:** corrige frases escritas por mim e devolve um resultado estruturado (correta ou não, versão corrigida e explicação)
- **Gerar exercícios:** cria exercícios de completar lacunas sobre um tema de gramática
- **Quiz de katakana:** funciona offline, sem usar a API

## O que este projeto mostra

- **Integração com API de LLM** usando o SDK oficial da Anthropic
- **Engenharia de prompt:** prompt de sistema definindo o papel do "professor" e prompts específicos para cada tarefa
- **Saída estruturada:** a correção pede a resposta em JSON e o código interpreta e valida esse JSON, mesmo quando a IA escreve texto extra em volta
- **Segurança:** a chave da API fica em variável de ambiente, nunca no código
- **Testes sem gastar API:** um cliente falso substitui a API nos testes automatizados

## Como rodar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Crie uma chave em [console.anthropic.com](https://console.anthropic.com) e defina a variável de ambiente:

```bash
# Linux/macOS
export ANTHROPIC_API_KEY="sua-chave"

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="sua-chave"
```

3. Rode:

```bash
python main.py
```

Opcional: escolha outro modelo com a variável `NIHONGO_MODELO`.

Para rodar os testes:

```bash
pytest
```

## Estrutura

```
nihongo-ai/
├── main.py          # menu do terminal
├── assistente.py    # chamadas à API do Claude e interpretação das respostas
├── katakana.py      # quiz offline
└── tests/           # testes com pytest
```

## Próximos passos

- Interface web com FastAPI
- Histórico de erros para revisar os pontos fracos
- Quiz de hiragana e kanji básicos
