# Validador de Compatibilidade Currículo × Vaga

Sistema que lê um currículo em PDF e a descrição de uma vaga, mede o quanto os dois combinam (índice de aderência de 0 a 100), sugere "apto" ou "não apto" e exige a homologação de um recrutador antes de finalizar o parecer.


## Status

| Dia | Entrega | Status |
| --- | --- | --- |
| 23/09 | Glossário do domínio e primeira chamada à API do Gemini | Concluído |
| 24/09 | Esqueleto de Clean Architecture e extração de requisitos da vaga via LLM | Concluído |
| 25/09 | Entidades, invariantes e similaridade de cosseno com embeddings | Concluído |
| 28/09 | Leitura de currículo (PDF com texto e OCR) com fallback automático | Concluído |
| 29/09 | Repositório de pareceres e RAG simplificado | Concluído |
| 30/09 | Sandbox de Human-in-the-Loop com LangGraph | Concluído |
| 01/10 | Implementação HITL no núcleo da aplicação | Concluído |
| 02/10 | OCR e Visão Computacional | Em andamento |

## Como funciona

```mermaid
flowchart LR
    PDF[Currículo em PDF] --> LEITURA[Leitura: texto direto ou OCR]
    VAGA[Descrição da vaga] --> EXTRACAO[Extração de requisitos via LLM]
    LEITURA --> EMB[Embeddings]
    EXTRACAO --> EMB
    EMB --> INDICE[Índice de aderência 0 a 100]
    INDICE --> PARECER[Parecer sugerido]
    RAG[Pareceres históricos similares] --> PARECER
    PARECER --> HOMOLOG[Homologação humana]
```

Hoje a leitura do currículo, a extração de requisitos, o cálculo de similaridade e o RAG já existem e são testados separadamente. A ligação entre eles (o índice calculado dentro de um parecer) e a homologação humana entram nos próximos dias.

## Arquitetura

O projeto segue Clean Architecture com DDD, Ports & Adapters e SOLID. O código é dividido em quatro camadas, e as dependências sempre apontam para dentro: o domínio não conhece nada de fora, e só a camada mais externa sabe quais tecnologias estão em uso.

| Camada | Pasta | Responsabilidade | Pode importar |
| --- | --- | --- | --- |
| Domínio | `domain/` | Entidades e Value Objects com as regras de negócio (ex.: o índice nunca sai de 0 a 100) | Nada externo |
| Aplicação | `application/` | Ports (contratos) e casos de uso que orquestram o domínio | `domain/` |
| Infraestrutura | `infrastructure/` | Adapters que cumprem os Ports com tecnologia real: Gemini, Tesseract, pypdf, repositório em memória | `application/`, `domain/` |
| Interface | `interface/` | Ponto de entrada (CLI) e montagem das dependências | Todas |

Na prática: os casos de uso dependem de Ports (classes abstratas), nunca dos Adapters. Trocar o Gemini por outro provedor, ou o repositório em memória por um banco de dados, significa criar um novo Adapter, sem mexer no domínio nem nos casos de uso.

### Ordem de escrita (de dentro pra fora)

Para adicionar uma funcionalidade nova, escreva nesta ordem:

| Ordem | Camada | Exemplo no projeto | Por quê essa ordem |
| --- | --- | --- | --- |
| 1 | Domínio | `domain/value_objects/indice_aderencia.py`, `domain/entities/curriculo.py` | Não dependem de nada. |
| 2 | Port | `application/ports/leitor_de_curriculo.py` | Define o contrato; no máximo depende do domínio. |
| 3 | Caso de uso | `application/use_cases/analisar_compatibilidade.py` | Depende só dos Ports da linha 2. |
| 4 | Adapter | `infrastructure/ocr/leitor_pdf.py`, `infrastructure/ocr/leitor_ocr.py` | Implementa o Port da linha 2 com tecnologia real. |
| 5 | Interface | `interface/cli.py` | Liga cada Port ao seu Adapter; é a camada mais fácil de trocar. |

Em TDD, o teste do caso de uso é escrito antes da linha 3, usando um stub no lugar do Port.

Escreve-se de dentro pra fora porque o domínio e os casos de uso não podem depender de nada externo; lê-se de fora pra dentro porque é assim que alguém entende um sistema que não conhece, até chegar na regra de negócio.

## Estrutura de pastas

```
validador-curriculo-vaga/
├── domain/
│   ├── entities/
│   │   ├── curriculo.py
│   │   └── parecer_de_triagem.py
│   └── value_objects/
│       └── indice_aderencia.py
├── application/
│   ├── ports/
│   │   ├── extrator_de_requisitos.py
│   │   ├── leitor_de_curriculo.py
│   │   └── parecer_repository.py
│   └── use_cases/
│       ├── extrair_requisitos_da_vaga.py
│       ├── analisar_compatibilidade.py
│       └── homologar_parecer.py
├── infrastructure/
│   ├── llm/
│   │   ├── extrator_llm.py
│   │   └── rag_simplificado.py
│   ├── ocr/
│   │   ├── leitor_pdf.py
│   │   ├── leitor_ocr.py
│   │   └── leitor_com_fallback.py
│   ├── repositories/
│   │   └── parecer_repository_em_memoria.py
│   └── utils/
│       └── funcao_cosseno.py
├── interface/
│   └── cli.py
├── sandbox/                 # scripts exploratórios e de verificação manual
│   ├── primeira_chamada_llm.py
│   ├── embeddings_similaridade.py
│   ├── comparativo_rag.py
│   └── langgraph_hitl.py
├── tests/                   # testes automatizados (TDD)
├── docs/
│   └── modelo-dominio.md    # glossário do domínio
├── environment.yml          # dependências (conda)
├── pytest.ini               # configuração do pytest
├── .gitignore
└── .env                     # não versionado: contém a chave da API
```

Os arquivos `__init__.py` das pastas foram omitidos da árvore.

## Stack

| Item | Uso |
| --- | --- |
| Python 3.11 | Linguagem do projeto |
| Miniconda (`environment.yml`) | Ambiente e dependências, iguais em Windows e Linux |
| Gemini via `google-genai` | `gemini-2.5-flash` para texto, `gemini-embedding-001` para embeddings |
| `python-dotenv` | Lê a chave da API do arquivo `.env` |
| `pytest` | Testes automatizados (TDD) |
| `numpy` | Cálculo da similaridade de cosseno |
| `pypdf` | Leitura de PDF com camada de texto |
| Tesseract + `pytesseract` | OCR de currículos escaneados |
| Poppler + `pdf2image` | Conversão de páginas de PDF em imagem para o OCR |
| LangGraph | Sandbox de Human-in-the-Loop com pausa e retomada (`interrupt()`) |

## Instalação

**1. Instale o Miniconda** ([docs.conda.io](https://docs.conda.io/en/latest/miniconda.html)) e confirme com `conda --version`.

**2. Clone o repositório e crie o ambiente** (os comandos são os mesmos no Windows e no Linux):

```bash
git clone <url-do-repositorio>
cd validador-curriculo-vaga
conda env create -f environment.yml
conda activate validador-curriculo-vaga
```

O `environment.yml` já instala o Tesseract e o Poppler, então não é preciso instalar nada pelo sistema operacional.

**3. Crie o arquivo `.env`** na raiz do projeto:

```
GEMINI_API_KEY=sua-chave-aqui
```

Esse arquivo está no `.gitignore` e nunca deve ser commitado.

**4. Confira o idioma português do OCR.** Rode `tesseract --list-langs` com o ambiente ativo. Se `por` não aparecer na lista, baixe o arquivo `por.traineddata` de [github.com/tesseract-ocr/tessdata](https://github.com/tesseract-ocr/tessdata) e copie para a pasta `tessdata` mostrada na primeira linha da saída do comando.

**5. Rode os testes** para confirmar que está tudo certo:

```bash
pytest tests/ -v
```

## Como usar

Rode todos os comandos a partir da raiz do projeto, com o ambiente conda ativo.

**Extrair os requisitos de uma vaga (CLI):**

```bash
echo "Vaga de backend Python pleno, 2 anos de experiência, FastAPI e PostgreSQL" | python -m interface.cli
```

A saída é um JSON com os requisitos e o nível da vaga.

**Scripts de verificação manual** (chamam APIs ou leem arquivos reais, por isso ficam fora dos testes automatizados):

| Comando | O que faz |
| --- | --- |
| `python -m sandbox.primeira_chamada_llm` | Faz uma chamada simples ao Gemini e mostra a resposta e os tokens usados |
| `python -m sandbox.embeddings_similaridade` | Calcula a similaridade entre dois textos usando embeddings reais |
| `python -m sandbox.comparativo_rag` | Gera a mesma justificativa com e sem contexto recuperado (RAG) |
| `python -m sandbox.langgraph_hitl` | Executa o fluxo de Human-in-the-Loop com LangGraph: pausa no `interrupt()` e retoma com a decisão do recrutador |

Use sempre `python -m pasta.arquivo` (sem o `.py`). Rodando `python sandbox/arquivo.py`, o Python não enxerga a raiz do projeto e os imports de `infrastructure/` e `application/` falham.

## Componentes

| Arquivo | Camada | O que faz |
| --- | --- | --- |
| `domain/value_objects/indice_aderencia.py` | Domínio | Value Object imutável; recusa valores fora de 0 a 100 já no construtor |
| `domain/entities/curriculo.py` | Domínio | Entidade com id e texto; recusa texto vazio |
| `domain/entities/parecer_de_triagem.py` | Domínio | Entidade com índice, sugestão da IA e status (`pendente`, `homologado`, `rejeitado`); `homologar()` é a única saída de `pendente` e registra a trilha de auditoria |
| `application/ports/extrator_de_requisitos.py` | Port | Contrato: texto da vaga → requisitos estruturados |
| `application/ports/leitor_de_curriculo.py` | Port | Contrato: caminho do arquivo → texto do currículo |
| `application/ports/parecer_repository.py` | Port | Contrato de persistência de pareceres (`salvar`, `listar_todos`) |
| `application/use_cases/extrair_requisitos_da_vaga.py` | Caso de uso | Delega a extração de requisitos ao Port |
| `application/use_cases/analisar_compatibilidade.py` | Caso de uso | Lê o currículo e extrai os requisitos da vaga numa só chamada |
| `application/use_cases/homologar_parecer.py` | Caso de uso | Aplica a decisão do recrutador ao parecer e o persiste no repositório |
| `infrastructure/llm/extrator_llm.py` | Adapter | Chama o Gemini pedindo JSON puro e temperatura 0 |
| `infrastructure/llm/rag_simplificado.py` | Infraestrutura | Ranqueia pareceres históricos por similaridade de cosseno e monta o prompt com contexto |
| `infrastructure/ocr/leitor_pdf.py` | Adapter | Lê o texto direto do PDF com pypdf |
| `infrastructure/ocr/leitor_ocr.py` | Adapter | Converte as páginas em imagem (Poppler) e reconhece o texto em português (Tesseract) |
| `infrastructure/ocr/leitor_com_fallback.py` | Adapter | Tenta o texto direto; se vier com menos de 20 caracteres, usa o OCR |
| `infrastructure/repositories/parecer_repository_em_memoria.py` | Adapter | Guarda os pareceres numa lista em memória |
| `infrastructure/utils/funcao_cosseno.py` | Infraestrutura | Função `cosseno` de similaridade entre vetores de embedding (usa numpy) |
| `interface/cli.py` | Interface | Lê a vaga da entrada padrão, monta as dependências e imprime os requisitos |

## Testes

O projeto é desenvolvido com TDD: cada teste é escrito antes do código (Red) e o código mínimo é escrito em seguida para fazê-lo passar (Green). Os testes usam stubs no lugar dos Adapters, então rodam sem internet, sem chave de API e sem arquivos reais.

| Arquivo | O que cobre |
| --- | --- |
| `tests/test_extrair_requisitos_da_vaga.py` | O caso de uso delega a extração ao Port (com stub) |
| `tests/test_indice_aderencia.py` | As invariantes do índice: aceita 0 a 100, recusa acima de 100 e negativos |
| `tests/test_cosseno.py` | A fórmula de cosseno com vetores conhecidos (idênticos = 1, perpendiculares = 0) |
| `tests/test_leitor_fallback.py` | A escolha entre texto direto e OCR (com stubs) |
| `tests/test_analisar_compatibilidade.py` | A orquestração de leitura e extração (com stubs) |
| `tests/test_parecer_repository_em_memoria.py` | Salvar e listar pareceres |
| `tests/test_rag_simplificado.py` | O ranking por similaridade e a montagem do prompt com contexto |
| `tests/test_parecer_de_triagem.py` | A entidade recusa homologar duas vezes e recusa decisão inválida |
| `tests/test_homologar_parecer.py` | O caso de uso aplica a decisão e persiste o parecer (com stub do repositório) |

O que depende de API ou de arquivo real é verificado manualmente com os scripts de `sandbox/`: o Adapter do Gemini, a leitura de PDFs reais (OCR e fallback), os embeddings reais e o comparativo do RAG. O sandbox de LangGraph (dia 30) também não tem testes automatizados: ele é exploratório e existe para comparar duas formas de modelar a homologação humana.

## Human-in-the-Loop com LangGraph (sandbox)

O `sandbox/langgraph_hitl.py` testa uma forma de pausar o fluxo até que um recrutador decida. No LangGraph, o fluxo é um grafo: **nós** são funções, **arestas** ligam um nó ao próximo e um **estado** compartilhado guarda os dados entre eles (`caso`, `parecer_sugerido`, `decisao_humana`).

```mermaid
flowchart LR
    INICIO([START]) --> GERAR[gerar_parecer]
    GERAR --> AGUARDAR[aguardar_homologacao]
    AGUARDAR -->|homologado| APROVA[processar_aprovacao]
    AGUARDAR -->|rejeitado| REJEITA[processar_rejeicao]
    APROVA --> FIM([END])
    REJEITA --> FIM
```

Como a pausa funciona:

1. A primeira chamada `app.invoke(...)` roda `gerar_parecer` e entra em `aguardar_homologacao`. O parecer é fixo (mock); num sistema real, a chamada ao LLM entraria nesse nó.
2. Dentro de `aguardar_homologacao`, `interrupt(...)` para a execução e devolve o parecer sugerido para fora do grafo.
3. O checkpointer (`InMemorySaver`) guarda o estado do grafo, identificado pelo `thread_id` (`"caso-001"`).
4. A segunda chamada, `app.invoke(Command(resume=decisao), config=config)`, retoma do ponto onde parou. A decisão do recrutador vira o valor de retorno do `interrupt()`.

O `InMemorySaver` guarda o estado só enquanto o processo está rodando: se o programa fechar entre a pausa e a decisão, o estado se perde. Num sistema real, o checkpointer precisaria gravar em banco.

## Próximos passos

| Dia | Entrega |
| --- | --- |
| 02/10 | Leitor multimodal (visão) e comparativo entre texto direto, OCR e multimodal |
