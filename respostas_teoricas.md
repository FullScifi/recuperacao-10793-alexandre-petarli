# Respostas Teóricas — UFCD 10793 (Fundamentos de Python)

## 3.1 Introdução ao Python:

### 1. Três vantagens do Python face a Java ou C++
Python destaca-se pela sintaxe limpa e legível, reduzindo o código repetitivo (por exemplo, imprimir algo exige apenas "print("Olá")" em vez de uma classe e método "main" verbosos como em Java). Tem tipagem dinâmica e forte, permitindo criar variáveis sem declarar tipos explicitamente (ex.: "preco = 45.99"), acelerando a prototipagem. Possui um ecossistema vasto para dados e automação, permitindo análises complexas em poucas linhas com bibliotecas como "pandas" e "matplotlib", ao contrário de C++ que exige maior gestão manual de memória e compilação.

### 2. Diferença principal entre Python 2 e Python 3 e uso do Python 3
A diferença mais emblemática está no tratamento de texto e strings ("str" em Python 3 é Unicode por omissão, enquanto em Python 2 era ASCII e exigia prefixo "u" para Unicode) e em mudanças sintáticas como "print()" passar a função e a divisão "/" devolver sempre "float". O Python 2 atingiu o fim do suporte oficial em 2020, não recebendo atualizações de segurança nem suporte nas bibliotecas modernas. Por isso, deve usar-se sempre Python 3 em projetos novos para garantir compatibilidade, segurança e manutenção a longo prazo.

### 3. O que é o Jupyter Notebook e quando é mais útil que um script ".py"
O Jupyter Notebook é um ambiente interativo baseado em células que permite combinar código executável, texto formatado em Markdown, equações e visualizações no mesmo documento. É especialmente útil em análise exploratória de dados, ciência de dados, machine learning e documentação didática, pois permite executar e inspecionar blocos de código isoladamente sem reprocessar todo o ficheiro. Já os scripts ".py" são mais indicados para aplicações em produção, pipelines automatizados e módulos reutilizáveis.

## 3.2 Tipos de Dados e Controlo de Fluxo:

### 4. Diferença entre lista e dicionário
Uma lista ("list") é uma coleção ordenada e mutável de elementos acedidos por índice numérico inteiro ("0, 1, 2..."), ideal para sequências como uma lista de nomes de clientes ou registos ordenados. Um dicionário ("dict") é uma coleção de pares "chave: valor" (mutável e, a partir do Python 3.7+, com preservação da ordem de inserção) onde o acesso é feito pela chave, sendo ideal para representar entidades com atributos nomeados, como "{"nome": "Teclado", "preco": 45.99}".

### 5. Diferença entre ciclo "for" e ciclo "while"
O ciclo "for" itera sobre os elementos de uma sequência ou iterável (listas, intervalos "range", ficheiros, geradores) quando o conjunto de itens ou o número de passos é conhecido ou delimitado pela coleção. O ciclo "while" repete um bloco enquanto uma condição booleana se mantiver verdadeira, sendo preferível quando o término depende de um estado dinâmico ou evento externo (ex.: aguardar entrada válida do utilizador ou atingir um limite).

### 6. Compreensões de lista (list comprehensions)
As compreensões de lista são uma forma concisa e expressiva de construir novas listas aplicando uma expressão e, opcionalmente, um filtro a um iterável numa única linha.

### Reescrita do código:
resultado = [i ** 2 for i in range(10) if i % 2 == 0]

### 3.3 Funções e POO

### 7. Decorador em Python
Um decorador é uma função de ordem superior que recebe outra função, estende ou altera o seu comportamento sem modificar o seu código-fonte, sendo aplicado com a sintaxe "@decorador". Um caso de uso prático é o registo de logs ou medição de tempo de execução: um decorador "@cronometrar" pode registar o instante inicial e final de várias funções de processamento sem duplicar código em cada uma.

### 8. Herança em Programação Orientada a Objetos e vantagens
A herança permite que uma classe filha (subclasse) reutilize e estenda atributos e métodos definidos numa classe pai (superclasse), podendo especializar ou sobrepor comportamentos. No reaproveitamento de código, evita duplicação de lógica comum (como validação de dados ou formatação base) e facilita a manutenção centralizada. Além disso, promove o polimorfismo, permitindo tratar diferentes subclasses de forma uniforme através da interface comum.

### 9. O que é um gerador ("generator"), diferença para uma lista e vantagem de memória
Um gerador é uma função ou expressão que produz valores sob demanda usando a palavra-chave "yield", suspendendo e retomando o seu estado entre cada iteração. Ao contrário de uma lista normal, que constrói e armazena todos os elementos em memória de uma só vez, o gerador calcula apenas o próximo valor quando solicitado. A grande vantagem é a eficiência de memória, tornando possível processar ficheiros grandes ou sequências longas com consumo de memória praticamente constante.