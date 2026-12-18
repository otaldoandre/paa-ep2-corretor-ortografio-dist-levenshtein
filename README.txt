================================================================================
PROJETO E ANALISE DE ALGORITMOS - EP2
Corretor Ortografico Baseado em Distancia de Levenshtein
================================================================================

Integrantes:
- [Nome Completo 1] - [RA 1]
- Rick Robert Tomaz Rezende - 831595
- [Nome Completo 3] - [RA 3]

Video: [Link do video]

--------------------------------------------------------------------------------
1. REQUISITOS E INSTALACAO
--------------------------------------------------------------------------------
[Descrever a versao do Python exigida, sistema operacional/IDE de teste e se ha bibliotecas externas ou nao]

--------------------------------------------------------------------------------
2. EXECUCAO
--------------------------------------------------------------------------------
[Explicar o comando de execucao padrao e a ordem dos argumentos]

    python corretor.py br-utf8.txt entrada.txt saida.txt

[Explicar o formato esperado dos arquivos de entrada e saida]

--------------------------------------------------------------------------------
3. ESTRUTURA DOS ARQUIVOS
--------------------------------------------------------------------------------
- corretor.py  -> [Descrever o arquivo principal e suas funcoes]
- README.txt   -> este arquivo.
- br-utf8.txt  -> [Descrever o dicionario fornecido]
- testes/      -> [Descrever os arquivos de entrada e saida esperada]
- entrada.txt, saida.txt -> [Descrever os arquivos de exemplo]

--------------------------------------------------------------------------------
4. SOLUCAO POR PROGRAMACAO DINAMICA
--------------------------------------------------------------------------------

Pseudocodigo:

    carregarDicionario(caminho)
        [Inserir pseudocodigo]

    extrairPalavras(texto)
        [Inserir pseudocodigo]

    distanciaLevenshtein(a, b)
        m <- comprimento(a)
        n <- comprimento(b)
        criar matriz D[0..m][0..n]

        para i de 0 ate m faca
            D[i][0] <- i
        fim-para

        para j de 0 ate n faca
            D[0][j] <- j
        fim-para

        para i de 1 ate m faca
            para j de 1 ate n faca
                se a[i] = b[j] entao
                    c <- 0
                senao
                    c <- 1
                fim-se

                D[i][j] <- min(
                    D[i - 1][j] + 1,      // remocao de a[i]
                    D[i][j - 1] + 1,      // insercao de b[j]
                    D[i - 1][j - 1] + c   // manutencao (c = 0) ou substituicao (c = 1)
                )
            fim-para
        fim-para

        retornar D[m][n]

    sugerirCorrecoes(palavra, dicionario, k)
        [Inserir pseudocodigo]

4.1 Definicao dos subproblemas e significado das celulas
    Sejam A = a_1 a_2 ... a_m e B = b_1 b_2 ... b_n duas sequencias de
    caracteres de comprimentos m = |A| e n = |B|, respectivamente.

    Cada subproblema e definido pelo par de indices (i, j), com 0 <= i <= m
    e 0 <= j <= n, e seu valor e armazenado na celula D[i, j] de uma tabela
    bidimensional:

    - Significado de D[i, j]: representa a distancia de Levenshtein (menor
      numero de operacoes de insercao, remocao ou substituicao, todas com
      custo 1) necessaria para transformar o prefixo A[1..i] (os i primeiros
      caracteres de A) no prefixo B[1..j] (os j primeiros caracteres de B).
    - Prefixo vazio: quando i = 0 ou j = 0, o prefixo correspondente e a
      sequencia vazia (string vazia "").
    - Dimensoes da tabela: a tabela D possui (m + 1) linhas (indices 0 a m)
      e (n + 1) colunas (indices 0 a n). O problema original consiste em
      determinar o valor da celula D[m, n].

4.2 Casos basicos
    Os casos basicos correspondem as transformacoes envolvendo a sequencia
    vazia e preenchem a primeira coluna e a primeira linha da tabela:

    - Primeira coluna (j = 0): transformar um prefixo de A com i caracteres
      na sequencia vazia exige exatamente i operacoes de remocao. Logo:
          D[i, 0] = i   (para 0 <= i <= m)

    - Primeira linha (i = 0): transformar a sequencia vazia em um prefixo de
      B com j caracteres exige exatamente j operacoes de insercao. Logo:
          D[0, j] = j   (para 0 <= j <= n)

    Em particular, D[0, 0] = 0, pois nenhuma operacao e necessaria para
    transformar a sequencia vazia nela mesma. Esses casos garantem tambem o
    funcionamento direto da funcao quando uma ou ambas as entradas sao
    strings vazias.

4.3 Recorrencia e ordem de preenchimento
    Para 1 <= i <= m e 1 <= j <= n, define-se a funcao de custo de
    alinhamento c(i, j) entre o i-esimo caractere de A e o j-esimo caractere
    de B:

        c(i, j) = 0, se a_i = b_j
        c(i, j) = 1, se a_i != b_j

    A relacao de recorrencia para D[i, j] e dada por:

        D[i, j] = min(
            D[i - 1, j] + 1,           (remocao de a_i)
            D[i, j - 1] + 1,           (insercao de b_j)
            D[i - 1, j - 1] + c(i, j)  (manutencao se a_i = b_j ou
                                        substituicao se a_i != b_j)
        )

    Ordem iterativa de preenchimento:
    Cada celula D[i, j] depende exclusivamente de tres celulas ja calculadas:
    a celula imediatamente acima (D[i - 1, j]), a celula imediatamente a
    esquerda (D[i, j - 1]) e a celula na diagonal superior esquerda
    (D[i - 1, j - 1]).

    Portanto, apos inicializar a primeira coluna (D[i, 0]) e a primeira linha
    (D[0, j]), a tabela e preenchida de forma iterativa linha por linha (i
    variando de 1 ate m) e, em cada linha, da esquerda para a direita (j
    variando de 1 ate n). Essa ordem respeita todas as dependencias de
    subproblemas e garante que, ao final, D[m, n] contenha a distancia otima
    entre A e B.

    (Observacao de implementacao: como a indexacao de strings em Python
    inicia em 0, os caracteres a_i e b_j correspondem a a[i - 1] e b[j - 1]
    no codigo.)

4.4 Justificativa da correcao e exemplo
    [Justificar a correcao da recorrencia e ilustrar com um exemplo preenchido passo a passo]

4.5 Otimizacoes / reutilizacao de resultados (se houver)
    [Explicar cache de sugestoes ou outras otimizacoes e seus efeitos]

--------------------------------------------------------------------------------
5. ANALISE DE COMPLEXIDADE
--------------------------------------------------------------------------------
[Definir as variaveis utilizadas: tamanho do texto, numero de palavras distintas do dicionario, comprimentos das palavras, ocorrencias desconhecidas, etc.]

5.1 Complexidade de tempo
    - distanciaLevenshtein:
      Sejam m = |A| e n = |B| os comprimentos das duas strings recebidas.
      * Alocacao da matriz de dimensoes (m + 1) x (n + 1):
        Theta((m + 1)(n + 1)).
      * Inicializacao dos casos basicos: m + 1 atribuicoes na primeira coluna
        (Theta(m + 1)) e n + 1 atribuicoes na primeira linha (Theta(n + 1)).
      * Preenchimento das celulas internas: dois lacos aninhados executando
        m * n iteracoes, onde cada iteracao realiza comparacoes de caracteres,
        tres somas e o minimo de tres valores em tempo constante Theta(1),
        totalizando Theta(m * n).
      * Somando todas as etapas, a complexidade de tempo da funcao e
        Theta((m + 1)(n + 1)). Mantem-se a forma (m + 1)(n + 1) em vez de
        apenas m * n para refletir corretamente os casos em que m = 0 ou
        n = 0, nos quais a tabela ainda e criada e inicializada.
    - carregarDicionario: [Inserir analise]
    - extrairPalavras (percorrer o texto): [Inserir analise]
    - consulta ao dicionario: [Inserir analise]
    - sugerirCorrecoes (selecionar e ordenar sugestoes): [Inserir analise]
    - Complexidade total: [Inserir analise]

5.2 Complexidade de espaco
    - Tabela de Programacao Dinamica:
      Para duas strings de comprimentos m = |A| e n = |B|, a funcao
      distanciaLevenshtein constroi explicitamente a matriz bidimensional
      completa D com (m + 1) linhas e (n + 1) colunas de inteiros, alem de um
      numero constante Theta(1) de variaveis escalares auxiliares (m, n, i, j,
      custo, remocao, insercao, substituicao). Assim, a complexidade de
      espaco da funcao e Theta((m + 1)(n + 1)).
    - Dicionario e estruturas auxiliares: [Inserir analise]
    - Cache/reuso de sugestoes (se houver): [Inserir analise]
    - Complexidade total: [Inserir analise]

--------------------------------------------------------------------------------
6. TESTES (COMO EXECUTAR E O QUE CADA CASO VERIFICA)
--------------------------------------------------------------------------------
Os casos de teste estao organizados na pasta testes/, compostos por pares de
arquivos de entrada (testeXX_in.txt) e suas saidas esperadas (testeXX_out.txt).
Todos os testes utilizam exclusivamente o dicionario original br-utf8.txt
fornecido junto ao enunciado, sem alteracoes.

6.1 Como executar os testes
    [Inserir comando para executar um teste individual]
    [Inserir comando para comparar com a saida esperada no Windows/PowerShell]
    [Inserir comando em lote para executar todos os testes]

    Checklist de verificacao em cada saida:
    [ ] Totais (TOTAL_PALAVRAS e TOTAL_DESCONHECIDAS)
    [ ] Posicoes das palavras (linha e coluna)
    [ ] Distancias de Levenshtein calculadas
    [ ] Ordem das sugestoes (distancia crescente e desempate lexicografico)
    [ ] Ausencia de candidatas repetidas em cada bloco

6.2 Descricao do que cada caso de teste verifica
    - Teste 01 (teste01_in.txt / teste01_out.txt) - Exemplo do enunciado: [Descrever]
    - Teste 02 (teste02_in.txt / teste02_out.txt) - Texto vazio: [Descrever]
    - Teste 03 (teste03_in.txt / teste03_out.txt) - Texto sem letras: [Descrever]
    - Teste 04 (teste04_in.txt / teste04_out.txt) - Texto inteiramente reconhecido: [Descrever]
    - Teste 05 (teste05_in.txt / teste05_out.txt) - Varios paragrafos e linhas vazias: [Descrever]
    - Teste 06 (teste06_in.txt / teste06_out.txt) - Maiusculas e minusculas: [Descrever]
    - Teste 07 (teste07_in.txt / teste07_out.txt) - Palavras acentuadas: [Descrever]
    - Teste 08 (teste08_in.txt / teste08_out.txt) - Pontuacao junto as palavras: [Descrever]
    - Teste 09 (teste09_in.txt / teste09_out.txt) - Numeros, hifens e apostrofos como separadores: [Descrever]
    - Teste 10 (teste10_in.txt / teste10_out.txt) - Espacos e tabulacoes: [Descrever]
    - Teste 11 (teste11_in.txt / teste11_out.txt) - Palavra desconhecida repetida (mesma linha e linhas diferentes): [Descrever]
    - Teste 12 (teste12_in.txt / teste12_out.txt) - Insercao, remocao e substituicao: [Descrever]
    - Teste 13 (teste13_in.txt / teste13_out.txt) - Combinacao de operacoes: [Descrever]
    - Teste 14 (teste14_in.txt / teste14_out.txt) - Empates entre mais de tres candidatas: [Descrever]

--------------------------------------------------------------------------------
7. USO DE FERRAMENTAS DE IA
--------------------------------------------------------------------------------
- Ferramentas usadas: [Listar ou informar que nao houve uso]
- Como foram aplicadas (codigo, testes, README, slides, etc.): [Descrever]