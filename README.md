# Trabalho de Recuperação — UFCD 10793: Fundamentos de Python

* **Formando:** Alexandre Petarli
* **UFCD:** 10793 — Fundamentos de Python
* **Entidade Formadora:** IEFP — Formação Profissional

---

## Descrição do Projeto e Estrutura de Ficheiros

Este repositório contém a resolução completa do trabalho de recuperação da UFCD 10793, abrangendo fundamentos teóricos da linguagem Python, manipulação de estruturas de dados, leitura/escrita de ficheiros CSV, geradores, Programação Orientada a Objetos (POO), análise exploratória e visualização de dados, bem como testes unitários automatizados.

| Ficheiro | Descrição |
| :--- | :--- |
| `README.md` | Documentação geral do projeto, estrutura do repositório e instruções de execução. |
| `respostas_teoricas.md` | **Parte I:** Respostas fundamentadas às questões teóricas sobre Python, tipos de dados, controlo de fluxo, funções e POO. |
| `vendas.csv` | Conjunto de dados base utilizado nos exercícios de manipulação de CSV, geradores e análise final. |
| `ex1_dados.py` | **Parte II (Ex. 1):** Funções de filtragem, cálculo de médias, máximos, valor de stock e ordenação sobre listas de dicionários. |
| `ex2_csv.py` | **Parte II (Ex. 2):** Leitura e processamento de `vendas.csv` utilizando exclusivamente o módulo nativo `csv`, gerando `resumo_vendas.csv`. |
| `ex3_geradores.py` | **Parte II (Ex. 3):** Implementação de geradores (`yield`) para a sequência de Fibonacci e leitura/filtragem linha a linha de ficheiros CSV. |
| `ex4_poo.py` | **Parte II (Ex. 4):** Hierarquia de classes (`Produto`, `ProdutoInformatica`, `ProdutoAlimentar`) com `@property`, `@staticmethod` e polimorfismo. |
| `projecto_final.py` | **Parte III:** Análise completa de vendas com Pandas e NumPy, geração do painel gráfico `relatorio_vendas.png` (2x2) e exportação de `relatorio_final.csv`. |
| `testes.py` | Suite de testes unitários com `unittest` para validação das classes POO e das funções de manipulação de dados. |
| `relatorio_vendas.png` | Painel visual (4 gráficos em grelha 2x2 a 150 DPI) gerado pelo script `projecto_final.py`. |
| `relatorio_final.csv` | Resumo estatístico final por vendedor exportado pelo script `projecto_final.py`. |

---

## Requisitos e Instruções de Execução

### Pré-requisitos
* **Python:** Versão **3.10** ou superior.
* **Bibliotecas externas:** `pandas`, `numpy` e `matplotlib`.

### Instalação das Dependências
No terminal, dentro da pasta raiz do projeto, instala as dependências necessárias através do `pip`:

pip install pandas numpy matplotlib