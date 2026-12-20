================================================================================
PROJETO E ANÁLISE DE ALGORITMOS - EP2
Corretor Ortográfico Baseado em Distância de Levenshtein
================================================================================

Integrantes:
- André Alves Paula da Costa - 834681
- Rick Robert Tomaz Rezende - 831595
- Vinicius Souza Rodrigues - 833212

Video: https://youtu.be/24bzwkgmBRM

--------------------------------------------------------------------------------
1. REQUISITOS E INSTALAÇÃO
--------------------------------------------------------------------------------
É necessário a versão de Python 3.15.2 para rodar a aplicação. Não é necessário instalar bibliotecas adicionais.

--------------------------------------------------------------------------------
2. EXECUÇÃO
--------------------------------------------------------------------------------
Para executar a aplicação é necessário informar o dicionário em UTF-8
('br-utf8.txt'), o texto de entrada ('entrada.txt') e o arquivo de
relatório de saída ('saida.txt'), nessa ordem:

python corretor.py br-utf8.txt entrada.txt saida.txt

Todos os arquivos são lidos e gravados em UTF-8. Por fim, o arquivo 'br-utf8.txt'
deve ser mantido sem alterações no seu conteúdo original.

--------------------------------------------------------------------------------
3. ESTRUTURA DOS ARQUIVOS
--------------------------------------------------------------------------------
   corretor.py   -> arquivo principal: lê o dicionário e o texto, contém
                    as funções carregarDicionario, extrairPalavras e sugerirCorrecoes,
                    e grava o relatório de saída.
   distanciaLevenshteinpy.py -> contém a função distanciaLevenshtein.
   README.txt    -> este arquivo.
   br-utf8.txt   -> dicionário fornecido em UTF-8 (original, sem edição).
   testes/       -> casos de teste: testeXX_in.txt (entrada) e
                    testeXX_out.txt (saída esperada).
   entrada.txt, saida.txt -> exemplo de entrada e saída gerados pelo programa.

--------------------------------------------------------------------------------
4. SOLUÇÃO POR PROGRAMAÇÃO DINÂMICA
--------------------------------------------------------------------------------

Pseudocódigo:

    carregarDicionario(caminho)
        palavras <- conjunto vazio

        para cada linha do arquivo caminho faça
            palavra <- minúsculas(remover espaços das extremidades de linha)
            se palavra não é vazia e palavra tem apenas letras então
                inserir palavra em palavras
            fim-se
        fim-para

        retornar palavras

    extrairPalavras(texto)
        resultado <- lista vazia
        se texto é vazio então
            retornar resultado
        fim-se

        trocar "\r\n" por "\n" em texto
        linha <- 1
        coluna <- 1
        colunaInicio <- 1
        palavra <- ""

        para cada caractere c de texto faça
            se c é letra então
                se palavra é vazia então
                    colunaInicio <- coluna
                fim-se
                palavra <- palavra + c
            senão
                se palavra não é vazia então
                    adicionar (linha, colunaInicio, palavra) a resultado
                    palavra <- ""
                fim-se
            fim-se

            se c = "\n" então
                linha <- linha + 1
                coluna <- 1
            senão
                coluna <- coluna + 1
            fim-se
        fim-para

        se palavra não é vazia então
            adicionar (linha, colunaInicio, palavra) a resultado
        fim-se

        retornar resultado

    distanciaLevenshtein(a, b)
        m <- comprimento(a)
        n <- comprimento(b)
        criar matriz D[0..m][0..n]

        para i de 0 até m faça
            D[i][0] <- i
        fim-para

        para j de 0 até n faça
            D[0][j] <- j
        fim-para

        para i de 1 até m faça
            para j de 1 até n faça
                se a[i] = b[j] então
                    c <- 0
                senão
                    c <- 1
                fim-se

                D[i][j] <- min(
                    D[i - 1][j] + 1,      // remoção de a[i]
                    D[i][j - 1] + 1,      // inserção de b[j]
                    D[i - 1][j - 1] + c   // manutenção (c = 0) ou substituição (c = 1)
                )
            fim-para
        fim-para

        retornar D[m][n]

    sugerirCorrecoes(palavra, dicionário, k)
        alvo <- minúsculas(palavra)
        candidatas <- lista vazia

        para cada termo em dicionário faça
            dist <- distanciaLevenshtein(alvo, termo)
            adicionar (dist, termo) a candidatas
        fim-para

        ordenar candidatas por distância crescente e, em caso de empate,
            pela ordem lexicográfica de termo

        retornar os k primeiros pares (termo, dist) de candidatas

4.1 Definição dos subproblemas e significado das células
    Sejam A = a_1 a_2 ... a_m e B = b_1 b_2 ... b_n duas sequências de
    caracteres de comprimentos m = |A| e n = |B|, respectivamente.

    Cada subproblema é definido pelo par de índices (i, j), com 0 <= i <= m
    e 0 <= j <= n, e seu valor é armazenado na célula D[i, j] de uma tabela
    bidimensional:

    - Significado de D[i, j]: representa a distância de Levenshtein (menor
      número de operações de inserção, remoção ou substituição, todas com
      custo 1) necessária para transformar o prefixo A[1..i] (os i primeiros
      caracteres de A) no prefixo B[1..j] (os j primeiros caracteres de B).
    - Prefixo vazio: quando i = 0 ou j = 0, o prefixo correspondente é a
      sequência vazia (string vazia "").
    - Dimensões da tabela: a tabela D possui (m + 1) linhas (índices 0 a m)
      e (n + 1) colunas (índices 0 a n). O problema original consiste em
      determinar o valor da célula D[m, n].

4.2 Casos básicos
    Os casos básicos correspondem às transformações envolvendo a sequência
    vazia e preenchem a primeira coluna e a primeira linha da tabela:

    - Primeira coluna (j = 0): transformar um prefixo de A com i caracteres
      na sequência vazia exige exatamente i operações de remoção. Logo:
          D[i, 0] = i   (para 0 <= i <= m)

    - Primeira linha (i = 0): transformar a sequência vazia em um prefixo de
      B com j caracteres exige exatamente j operações de inserção. Logo:
          D[0, j] = j   (para 0 <= j <= n)

    Em particular, D[0, 0] = 0, pois nenhuma operação é necessária para
    transformar a sequência vazia nela mesma. Esses casos garantem também o
    funcionamento direto da função quando uma ou ambas as entradas são
    strings vazias.

4.3 Recorrência e ordem de preenchimento
    Para 1 <= i <= m e 1 <= j <= n, define-se a função de custo de
    alinhamento c(i, j) entre o i-ésimo caractere de A e o j-ésimo caractere
    de B:

        c(i, j) = 0, se a_i = b_j
        c(i, j) = 1, se a_i != b_j

    A relação de recorrência para D[i, j] é dada por:

        D[i, j] = min(
            D[i - 1, j] + 1,           (remoção de a_i)
            D[i, j - 1] + 1,           (inserção de b_j)
            D[i - 1, j - 1] + c(i, j)  (manutenção se a_i = b_j ou
                                        substituição se a_i != b_j)
        )

    Ordem iterativa de preenchimento:
    Cada célula D[i, j] depende exclusivamente de três células já calculadas:
    a célula imediatamente acima (D[i - 1, j]), a célula imediatamente a
    esquerda (D[i, j - 1]) e a célula na diagonal superior esquerda
    (D[i - 1, j - 1]).

    Portanto, após inicializar a primeira coluna (D[i, 0]) e a primeira linha
    (D[0, j]), a tabela é preenchida de forma iterativa linha por linha (i
    variando de 1 até m) e, em cada linha, da esquerda para a direita (j
    variando de 1 até n). Essa ordem respeita todas as dependências de
    subproblemas e garante que, ao final, D[m, n] contenha a distância ótima
    entre A e B.

    (Observação de implementação: como a indexação de strings em Python
    inicia em 0, os caracteres a_i e b_j correspondem a a[i - 1] e b[j - 1]
    no código.)

4.4 Justificativa da correção e exemplo
    A recorrência da distância de Levenshtein é correta por subestrutura ótima e indução sobre (i + j).
Considere uma sequência ótima de edições que transforma A[1..i] em B[1..j] com custo mínimo D[i, j]:
- Se a última operação for remoção de A[i], o prefixo A[1..i-1] precisa virar B[1..j], logo o custo mínimo desse ramo é D[i - 1, j] + 1.
- Se a última operação for inserção de B[j], o prefixo A[1..i] precisa virar B[1..j-1], logo o custo mínimo desse ramo é D[i, j - 1] + 1.
- Se a última operação for alinhamento do último par (A[i], B[j]), o custo adicional é c(i, j) = 0 se A[i] = B[j] (manutenção) ou c(i, j) = 1 se A[i] != B[j] (substituição), exigindo custo D[i - 1, j - 1] + c(i, j).
Como qualquer sequência válida termina em um desses três casos e os subproblemas são independentes (o custo de editar prefixos não depende de escolhas posteriores), tomar o mínimo entre as três alternativas garante D[i, j]. A base D[i, 0] = i e D[0, j] = j é exata porque transformar uma string em vazia exige apenas deleções e o inverso exige apenas inserções.

    Exemplo: A = "kit" (m = 3) e B = "sit" (n = 3).

              e   s   i   t
        e     0   1   2   3
        k     1   1   2   3
        i     2   2   1   2
        t     3   3   2   1

    Ex.: D[2,2] (transformar "ki" em "si") =
         min(D[1,2] + 1, D[2,1] + 1, D[1,1] + c(2,2)) = min(3, 3, 1 + 0) = 1.
    Resultado: D[3,3] = min(D[2,3] + 1, D[3,2] + 1, D[2,2] + 0) = 1, que
    corresponde a substituir "k" por "s". (e = sequência vazia)

--------------------------------------------------------------------------------
5. ANÁLISE DE COMPLEXIDADE
--------------------------------------------------------------------------------
Variáveis:
  T = número de caracteres do texto; P = número de palavras do texto (P <= T)
  D = número de palavras distintas do dicionário
  L = comprimento médio das palavras do dicionário
  m, n = comprimentos das duas strings de distanciaLevenshtein (A e B)
  U = palavras desconhecidas distintas (em minúsculas)
  R = ocorrências desconhecidas no texto (U <= R <= P)
  k = 3 sugestões por palavra desconhecida (constante)

5.1 Complexidade de tempo
    - distanciaLevenshtein:
      Sejam m = |A| e n = |B| os comprimentos das duas strings recebidas.
      * Alocação da matriz de dimensões (m + 1) x (n + 1):
        Theta((m + 1)(n + 1)).
      * Inicialização dos casos básicos: m + 1 atribuições na primeira coluna
        (Theta(m + 1)) e n + 1 atribuições na primeira linha (Theta(n + 1)).
      * Preenchimento das células internas: dois laços aninhados executando
        m * n iterações, onde cada iteração realiza comparações de caracteres,
        três somas e o mínimo de três valores em tempo constante Theta(1),
        totalizando Theta(m * n).
      * Somando todas as etapas, a complexidade de tempo da função é
        Theta((m + 1)(n + 1)). Mantém-se a forma (m + 1)(n + 1) em vez de
        apenas m * n para refletir corretamente os casos em que m = 0 ou
        n = 0, nos quais a tabela ainda é criada e inicializada.
    - carregarDicionario:
        * A leitura do arquivo de dicionário percorre todas as palavras,
          armazenando-as em um conjunto (set) para consultas O(1). A complexidade
          de tempo é Theta(D * L) para ler e armazenar todas as palavras. O que
          equivale a Theta(D) se considerarmos L constante.
          Justificativa: cada palavra é lida, convertida e inserida no set em
          tempo proporcional ao seu comprimento, e isso se repete D vezes.
    - extrairPalavras (percorrer o texto):
        * Considerando T a quantidade de caracteres do texto, a função percorre
          cada caractere uma vez, realizando verificações de alfabeto e
          acumulando palavras. A complexidade de tempo é Theta(T).
          Justificativa: cada caractere é visitado uma única vez com trabalho
          constante, então o custo é linear no tamanho do texto.
    - consulta ao dicionário:
        * Cada uma das P palavras do texto é convertida para minúsculas e
          buscada no set, o que custa O(tamanho da palavra) em média. Somando
          todas as palavras, o total é O(T).
          Justificativa: o set evita percorrer o dicionário; o custo é só o de
          calcular o hash da palavra, e as palavras juntas têm no máximo T
          caracteres.
    - sugerirCorrecoes (selecionar e ordenar sugestões):
        * Seja m = |A| o tamanho da palavra desconhecida. A função chama
          distanciaLevenshtein uma vez para cada uma das D palavras do
          dicionário. Somando, as D chamadas custam
          Theta(sum (m + 1)(n_i + 1)) = Theta((m + 1) * D * (L + 1)).
        * As D candidatas são ordenadas por (distância, palavra): O(D * log(D))
          comparações, e cada comparação em empate custa O(L), ou seja,
          O(D * L * log(D)).
        * Cache: a função só roda para palavras desconhecidas distintas (U
          vezes), e não para cada ocorrência (R vezes). Uma palavra repetida
          reaproveita o resultado.
        * Tomando m próximo de L, uma chamada custa O(D * L * (L + log(D))).
    - Complexidade total:
        Carregar dicionário + extrair palavras + consultar + sugerir:
        O(D*L) + O(T) + O(T) + O(U * D * L * (L + log(D))).
        Considerando L e k constantes: O(D + T + U * D * log(D)).
        No pior caso U <= T, ou seja, O(T * D * log(D)).

5.2 Complexidade de espaço
    - Tabela de Programação Dinâmica:
      Para duas strings de comprimentos m = |A| e n = |B|, a função
      distanciaLevenshtein constrói explicitamente a matriz bidimensional
      completa D com (m + 1) linhas e (n + 1) colunas de inteiros, além de um
      número constante Theta(1) de variáveis escalares auxiliares (m, n, i, j,
      custo, remoção, inserção, substituição). Assim, a complexidade de
      espaço da função é Theta((m + 1)(n + 1)).
    - Dicionário e estruturas auxiliares:
        * O dicionário em memória ocupa Theta(D * L), pois guarda D palavras de
          comprimento médio L.
        * O texto e a lista de palavras ocupam O(T), pois as palavras juntas
          têm no máximo T caracteres.
        * Em sugerirCorrecoes, a lista temporária de candidatas (distância,
          palavra) tem D entradas, ou seja, O(D). Ela só guarda referências às
          palavras do dicionário, então já está incluída em O(D * L).
    - Cache/reuso de sugestões:
        * O cache guarda uma entrada por palavra desconhecida distinta, cada
          uma com k = 3 sugestões: O(U * k * L). Ele troca esse espaço extra
          por tempo, evitando recalcular R - U vezes.
    - Complexidade total:
        O(D*L + T + U*k*L + L^2) (o termo L^2 é a tabela da DP).
        Considerando L e k constantes: O(D + T).

--------------------------------------------------------------------------------
6. TESTES (COMO EXECUTAR E O QUE CADA CASO VERIFICA)
--------------------------------------------------------------------------------
Os casos de teste estão organizados na pasta testes/, compostos por pares de
arquivos de entrada (testeXX_in.txt) e suas saídas esperadas (testeXX_out.txt).
Todos os testes utilizam exclusivamente o dicionário original br-utf8.txt
fornecido junto ao enunciado, sem alterações.

6.1 Como executar os testes
- Teste individual (CMD):
python corretor.py br-utf8.txt testes\teste01_in.txt testes\teste01_out_gerado.txt
- Comparar com saída esperada (Windows/PowerShell):
fc.exe /W testes\teste01_out.txt testes\teste01_out_gerado.txt
Compare-Object (Get-Content testes\teste01_out.txt) (Get-Content testes\teste01_out_gerado.txt)
- Execução em lote (CMD):
for /L %i in (1,1,14) do (set "N=0%i" & call set "N=%%N:~-2%%" & call python corretor.py br-utf8.txt "testes\teste%%N%%_in.txt" "testes\teste%%N%%_out_gerado.txt" & call fc.exe /W "testes\teste%%N%%_out.txt" "testes\teste%%N%%_out_gerado.txt")


6.2 Descrição do que cada caso de teste verifica

    - Teste 01 (teste01_in.txt / teste01_out.txt) - Exemplo do enunciado: abertura da Canção do Exílio com CRLF e erros de inserção, omissão e substituição, além de palavra capitalizada ausente do dicionário.

    - Teste 02 (teste02_in.txt / teste02_out.txt) - Texto vazio: arquivo com 0 bytes deve gerar TOTAL_PALAVRAS 0 e TOTAL_DESCONHECIDAS 0 sem erro.

    - Teste 03 (teste03_in.txt / teste03_out.txt) - Texto sem letras: dígitos, símbolos e espaços/tabs não geram palavras (0 e 0).

    - Teste 04 (teste04_in.txt / teste04_out.txt) - Texto inteiramente reconhecido: todas as palavras existem no dicionário (TOTAL_DESCONHECIDAS 0).

    - Teste 05 (teste05_in.txt / teste05_out.txt) - Vários parágrafos e linhas vazias: numeração de linhas preserva linhas em branco na contagem.

    - Teste 06 (teste06_in.txt / teste06_out.txt) - Maiúsculas e minúsculas: consulta em lower() sem alterar palavra_original no relatório.

    - Teste 07 (teste07_in.txt / teste07_out.txt) - Palavras acentuadas: preserva cedilha e acentos (NFC), distinguindo formas com e sem acento.

    - Teste 08 (teste08_in.txt / teste08_out.txt) - Pontuação junto às palavras: vírgulas, pontos, parênteses e aspas não entram na palavra nem alteram a coluna inicial.

    - Teste 09 (teste09_in.txt / teste09_out.txt) - Números, hífens e apóstrofos como separadores: divide tokens compostos (ex.: hífen/apóstrofo/números) e ajusta colunas.

    - Teste 10 (teste10_in.txt / teste10_out.txt) - Espaços e tabulações: cada espaço ou tab conta 1 caractere na coluna.

    - Teste 11 (teste11_in.txt / teste11_out.txt) - Palavra desconhecida repetida (mesma linha e linhas diferentes): todas as ocorrências aparecem no relatório com suas respectivas posições.

    - Teste 12 (teste12_in.txt / teste12_out.txt) - Inserção, remoção e substituição: valida casos isolados de cada operação de edição com custo 1.

    - Teste 13 (teste13_in.txt / teste13_out.txt) - Combinação de operações: palavras exigindo múltiplas edições simultâneas.

    - Teste 14 (teste14_in.txt / teste14_out.txt) - Empates entre mais de três candidatas: verifica corte em k=3 e ordenação lexicográfica padrão do Python nos empates.

--------------------------------------------------------------------------------
7. USO DE FERRAMENTAS DE IA
--------------------------------------------------------------------------------
Foram utilizadas ferramentas de IA como apoio nas seguintes atividades:

Apoio na escrita dos tópicos 4.4 e 6 do README - GEMINI: auxílio na revisão e formalização do conteúdo relacionado à corretude do algoritmo e aos casos de teste.

Conferência das entradas e saídas - GEMINI: verificação da consistência entre os arquivos de entrada e as saídas esperadas.

Formalização dos testes - GEMINI: auxílio na organização e formalização dos casos de teste elaborados, verificando se os cenários contemplavam os casos exigidos.

Conferência da análise de complexidade - CLAUDE: comparação dos limites de tempo e espaço apresentados com o código implementado.

Redação da análise de complexidade - CLAUDE: apoio na definição das variáveis e análise do cache de sugestões e das complexidades totais. O conteúdo foi revisado e adaptado.

Elaboração da apresentação - CHATGPT: auxílio na adaptação da apresentação utilizada no EP1 para o EP2 (análise de complexidade + uso de IA).