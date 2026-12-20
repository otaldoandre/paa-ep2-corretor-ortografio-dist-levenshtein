================================================================================
PROJETO E ANALISE DE ALGORITMOS - EP2
Corretor Ortografico Baseado em Distancia de Levenshtein
================================================================================

Integrantes:
- André Alves Paula da Costa - 834681
- Rick Robert Tomaz Rezende - 831595
- Vinicius Souza Rodrigues - 833212

Video: https://youtu.be/24bzwkgmBRM

--------------------------------------------------------------------------------
1. REQUISITOS E INSTALACAO
--------------------------------------------------------------------------------
É necessário a versão de Python 3.15.2 para rodar a aplicação. Não é necessário instalar bibliotecas adicionais.

--------------------------------------------------------------------------------
2. EXECUCAO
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
                    as funções carregarDicionario, extrairPalavrase sugerirCorrecoes, 
                    e grava o relatório de saída.
   distanciaLevenshteinpy.py -> contém a função distanciaLevenshtein.
   README.txt    -> este arquivo.
   br-utf8.txt   -> dicionário fornecido em UTF-8 (original, sem edição).
   testes/       -> casos de teste: testeXX_in.txt (entrada) e
                    testeXX_out.txt (saída esperada).
   entrada.txt, saida.txt -> exemplo de entrada e saída gerados pelo programa.

--------------------------------------------------------------------------------
4. SOLUCAO POR PROGRAMACAO DINAMICA
--------------------------------------------------------------------------------

Pseudocodigo:

    carregarDicionario(caminho)
        palavras <- conjunto vazio

        para cada linha do arquivo caminho faca
            palavra <- minusculas(remover espacos das extremidades de linha)
            se palavra nao e vazia e palavra tem apenas letras entao
                inserir palavra em palavras
            fim-se
        fim-para

        retornar palavras

    extrairPalavras(texto)
        resultado <- lista vazia
        se texto e vazio entao
            retornar resultado
        fim-se

        trocar "\r\n" por "\n" em texto
        linha <- 1
        coluna <- 1
        colunaInicio <- 1
        palavra <- ""

        para cada caractere c de texto faca
            se c e letra entao
                se palavra e vazia entao
                    colunaInicio <- coluna
                fim-se
                palavra <- palavra + c
            senao
                se palavra nao e vazia entao
                    adicionar (linha, colunaInicio, palavra) a resultado
                    palavra <- ""
                fim-se
            fim-se

            se c = "\n" entao
                linha <- linha + 1
                coluna <- 1
            senao
                coluna <- coluna + 1
            fim-se
        fim-para

        se palavra nao e vazia entao
            adicionar (linha, colunaInicio, palavra) a resultado
        fim-se

        retornar resultado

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
        alvo <- minusculas(palavra)
        candidatas <- lista vazia

        para cada termo em dicionario faca
            dist <- distanciaLevenshtein(alvo, termo)
            adicionar (dist, termo) a candidatas
        fim-para

        ordenar candidatas por distancia crescente e, em caso de empate,
            pela ordem lexicografica de termo

        retornar os k primeiros pares (termo, dist) de candidatas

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
    A recorrencia da distancia de Levenshtein e correta por subestrutura otima e inducao sobre (i + j).
Considere uma sequencia otima de edicoes que transforma A[1..i] em B[1..j] com custo minimo D[i, j]:
- Se a ultima operacao for remocao de A[i], o prefixo A[1..i-1] precisa virar B[1..j], logo o custo minimo desse ramo e D[i - 1, j] + 1.
- Se a ultima operacao for insercao de B[j], o prefixo A[1..i] precisa virar B[1..j-1], logo o custo minimo desse ramo e D[i, j - 1] + 1.
- Se a ultima operacao for alinhamento do ultimo par (A[i], B[j]), o custo adicional e c(i, j) = 0 se A[i] = B[j] (manutencao) ou c(i, j) = 1 se A[i] != B[j] (substituicao), exigindo custo D[i - 1, j - 1] + c(i, j).
Como qualquer sequencia valida termina em um desses tres casos e os subproblemas sao independentes (o custo de editar prefixos nao depende de escolhas posteriores), tomar o minimo entre as tres alternativas garante D[i, j]. A base D[i, 0] = i e D[0, j] = j e exata porque transformar uma string em vazia exige apenas delecoes e o inverso exige apenas insercoes.

    Exemplo: A = "kit" (m = 3) e B = "sit" (n = 3).

              e   s   i   t
        e     0   1   2   3
        k     1   1   2   3
        i     2   2   1   2
        t     3   3   2   1

    Ex.: D[2,2] (transformar "ki" em "si") =
         min(D[1,2] + 1, D[2,1] + 1, D[1,1] + c(2,2)) = min(3, 3, 1 + 0) = 1.
    Resultado: D[3,3] = min(D[2,3] + 1, D[3,2] + 1, D[2,2] + 0) = 1, que
    corresponde a substituir "k" por "s". (e = sequencia vazia)

--------------------------------------------------------------------------------
5. ANALISE DE COMPLEXIDADE
--------------------------------------------------------------------------------
Variaveis:
  T = numero de caracteres do texto; P = numero de palavras do texto (P <= T)
  D = numero de palavras distintas do dicionario
  L = comprimento medio das palavras do dicionario
  m, n = comprimentos das duas strings de distanciaLevenshtein (A e B)
  U = palavras desconhecidas distintas (em minusculas)
  R = ocorrencias desconhecidas no texto (U <= R <= P)
  k = 3 sugestoes por palavra desconhecida (constante)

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
    - carregarDicionario:
        * A leitura do arquivo de dicionario percorre todas as palavras,
          armazenando-as em um conjunto (set) para consultas O(1). A complexidade
          de tempo e Theta(D * L) para ler e armazenar todas as palavras. O que
          equivale a Theta(D) se considerarmos L constante.
          Justificativa: cada palavra e lida, convertida e inserida no set em
          tempo proporcional ao seu comprimento, e isso se repete D vezes.
    - extrairPalavras (percorrer o texto):
        * Considerando T a quantidade de caracteres do texto, a funcao percorre
          cada caractere uma vez, realizando verificacoes de alfabeto e
          acumulando palavras. A complexidade de tempo e Theta(T).
          Justificativa: cada caractere e visitado uma unica vez com trabalho
          constante, entao o custo e linear no tamanho do texto.
    - consulta ao dicionario:
        * Cada uma das P palavras do texto e convertida para minusculas e
          buscada no set, o que custa O(tamanho da palavra) em media. Somando
          todas as palavras, o total e O(T).
          Justificativa: o set evita percorrer o dicionario; o custo e so o de
          calcular o hash da palavra, e as palavras juntas tem no maximo T
          caracteres.
    - sugerirCorrecoes (selecionar e ordenar sugestoes):
        * Seja m = |A| o tamanho da palavra desconhecida. A funcao chama
          distanciaLevenshtein uma vez para cada uma das D palavras do
          dicionario. Somando, as D chamadas custam
          Theta(sum (m + 1)(n_i + 1)) = Theta((m + 1) * D * (L + 1)).
        * As D candidatas sao ordenadas por (distancia, palavra): O(D * log(D))
          comparacoes, e cada comparacao em empate custa O(L), ou seja,
          O(D * L * log(D)).
        * Cache: a funcao so roda para palavras desconhecidas distintas (U
          vezes), e nao para cada ocorrencia (R vezes). Uma palavra repetida
          reaproveita o resultado.
        * Tomando m proximo de L, uma chamada custa O(D * L * (L + log(D))).
    - Complexidade total:
        Carregar dicionario + extrair palavras + consultar + sugerir:
        O(D*L) + O(T) + O(T) + O(U * D * L * (L + log(D))).
        Considerando L e k constantes: O(D + T + U * D * log(D)).
        No pior caso U <= T, ou seja, O(T * D * log(D)).

5.2 Complexidade de espaco
    - Tabela de Programacao Dinamica:
      Para duas strings de comprimentos m = |A| e n = |B|, a funcao
      distanciaLevenshtein constroi explicitamente a matriz bidimensional
      completa D com (m + 1) linhas e (n + 1) colunas de inteiros, alem de um
      numero constante Theta(1) de variaveis escalares auxiliares (m, n, i, j,
      custo, remocao, insercao, substituicao). Assim, a complexidade de
      espaco da funcao e Theta((m + 1)(n + 1)).
    - Dicionario e estruturas auxiliares:
        * O dicionario em memoria ocupa Theta(D * L), pois guarda D palavras de
          comprimento medio L.
        * O texto e a lista de palavras ocupam O(T), pois as palavras juntas
          tem no maximo T caracteres.
        * Em sugerirCorrecoes, a lista temporaria de candidatas (distancia,
          palavra) tem D entradas, ou seja, O(D). Ela so guarda referencias as
          palavras do dicionario, entao ja esta incluida em O(D * L).
    - Cache/reuso de sugestoes:
        * O cache guarda uma entrada por palavra desconhecida distinta, cada
          uma com k = 3 sugestoes: O(U * k * L). Ele troca esse espaco extra
          por tempo, evitando recalcular R - U vezes.
    - Complexidade total:
        O(D*L + T + U*k*L + L^2) (o termo L^2 e a tabela da DP).
        Considerando L e k constantes: O(D + T).

--------------------------------------------------------------------------------
6. TESTES (COMO EXECUTAR E O QUE CADA CASO VERIFICA)
--------------------------------------------------------------------------------
Os casos de teste estao organizados na pasta testes/, compostos por pares de
arquivos de entrada (testeXX_in.txt) e suas saidas esperadas (testeXX_out.txt).
Todos os testes utilizam exclusivamente o dicionario original br-utf8.txt
fornecido junto ao enunciado, sem alteracoes.

6.1 Como executar os testes
- Teste individual (CMD):
python corretor.py br-utf8.txt testes\teste01_in.txt testes\teste01_out_gerado.txt
- Comparar com saida esperada (Windows/PowerShell):
fc.exe /W testes\teste01_out.txt testes\teste01_out_gerado.txt
Compare-Object (Get-Content testes\teste01_out.txt) (Get-Content testes\teste01_out_gerado.txt)
- Execucao em lote (CMD):
for /L %i in (1,1,14) do (set "N=0%i" & call set "N=%%N:~-2%%" & call python corretor.py br-utf8.txt "testes\teste%%N%%_in.txt" "testes\teste%%N%%_out_gerado.txt" & call fc.exe /W "testes\teste%%N%%_out.txt" "testes\teste%%N%%_out_gerado.txt")


6.2 Descricao do que cada caso de teste verifica

    - Teste 01 (teste01_in.txt / teste01_out.txt) - Exemplo do enunciado: abertura da Cancao do Exilio com CRLF e erros de insercao, omissao e substituicao, alem de palavra capitalizada ausente do dicionario.
    
    - Teste 02 (teste02_in.txt / teste02_out.txt) - Texto vazio: arquivo com 0 bytes deve gerar TOTAL_PALAVRAS 0 e TOTAL_DESCONHECIDAS 0 sem erro.
    
    - Teste 03 (teste03_in.txt / teste03_out.txt) - Texto sem letras: digitos, simbolos e espacos/tabs nao geram palavras (0 e 0).
    
    - Teste 04 (teste04_in.txt / teste04_out.txt) - Texto inteiramente reconhecido: todas as palavras existem no dicionario (TOTAL_DESCONHECIDAS 0).
    
    - Teste 05 (teste05_in.txt / teste05_out.txt) - Varios paragrafos e linhas vazias: numeracao de linhas preserva linhas em branco na contagem.
    
    - Teste 06 (teste06_in.txt / teste06_out.txt) - Maiusculas e minusculas: consulta em lower() sem alterar palavra_original no relatorio.
    
    - Teste 07 (teste07_in.txt / teste07_out.txt) - Palavras acentuadas: preserva cedilha e acentos (NFC), distinguindo formas com e sem acento.
    
    - Teste 08 (teste08_in.txt / teste08_out.txt) - Pontuacao junto as palavras: virgulas, pontos, parenteses e aspas nao entram na palavra nem alteram a coluna inicial.
    
    - Teste 09 (teste09_in.txt / teste09_out.txt) - Numeros, hifens e apostrofos como separadores: divide tokens compostos (ex.: hifen/apostrofo/numeros) e ajusta colunas.
    
    - Teste 10 (teste10_in.txt / teste10_out.txt) - Espacos e tabulacoes: cada espaco ou tab conta 1 caractere na coluna.
    
    - Teste 11 (teste11_in.txt / teste11_out.txt) - Palavra desconhecida repetida (mesma linha e linhas diferentes): todas as ocorrencias aparecem no relatorio com suas respectivas posicoes.
    
    - Teste 12 (teste12_in.txt / teste12_out.txt) - Insercao, remocao e substituicao: valida casos isolados de cada operacao de edicao com custo 1.
    
    - Teste 13 (teste13_in.txt / teste13_out.txt) - Combinacao de operacoes: palavras exigindo multiplas edicoes simultaneas.
    
    - Teste 14 (teste14_in.txt / teste14_out.txt) - Empates entre mais de tres candidatas: verifica corte em k=3 e ordenacao lexicografica padrao do Python nos empates.

--------------------------------------------------------------------------------
7. USO DE FERRAMENTAS DE IA
--------------------------------------------------------------------------------
Foram utilizadas ferramentas de IA como apoio nas seguintes atividades:

Apoio na escrita dos tópicos 4.4 e 6 do README - GEMINI: auxílio na revisão e formalização do conteúdo relacionado à corretude do algoritmo e aos casos de teste.

Conferência das entradas e saídas - GEMINI: verificação da consistência entre os arquivos de entrada e as saídas esperadas.

Formalização dos testes - GEMINI: auxílio na organização e formalização dos casos de teste elaborados, verificando se os cenários contemplavam os casos exigidos.

Conferência da análise de complexidade - CLAUDE: comparação dos limites de tempo e espaço apresentados com o código implementado.

Redação da análise de complexidade - CLAUDE: apoio na definição das variáveis e análise do cache de sugestões e das complexidades totais. O conteúdo foi revisado e adaptado.

Elaboração da apresentação – CHATGPT: auxílio na adaptação da apresentação utilizada no EP1 para o EP2 (análise de complexidade + uso de IA).