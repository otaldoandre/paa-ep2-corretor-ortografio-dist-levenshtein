Projeto e Análise de Algoritmos - EP2: Corretor Ortográfico Baseado em Distância de Levenshtein

Integrantes:
- [Nome Completo 1] - [RA 1]
- [Nome Completo 2] - [RA 2]
- [Nome Completo 3] - [RA 3]

Vídeo: [Link do vídeo]

1. Requisitos e instalação
[Descrever a versão do Python exigida, sistema operacional/IDE de teste e se há bibliotecas externas ou não]

2. Execução
[Explicar o comando de execução padrão e a ordem dos argumentos]

   python corretor.py br-utf8.txt entrada.txt saida.txt

[Explicar o formato esperado dos arquivos de entrada e saída]

3. Estrutura dos arquivos
   corretor.py  -> [Descrever o arquivo principal e suas funções]
   README.txt   -> este arquivo.
   br-utf8.txt  -> [Descrever o dicionário fornecido]
   testes/      -> [Descrever os arquivos de entrada e saída esperada]
   entrada.txt, saida.txt -> [Descrever os arquivos de exemplo]

4. Solução por Programação Dinâmica

   Pseudocódigo

   carregarDicionario(caminho)
       [Inserir pseudocódigo]

   extrairPalavras(texto)
       [Inserir pseudocódigo]

   distanciaLevenshtein(a, b)
       [Inserir pseudocódigo]

   sugerirCorrecoes(palavra, dicionario, k)
       [Inserir pseudocódigo]

   4.1 Definição dos subproblemas e significado das células
       [Explicar o que representa D[i, j] e as dimensões da tabela]

   4.2 Casos básicos
       [Explicar D[i, 0] e D[0, j]]

   4.3 Recorrência e ordem de preenchimento
       [Apresentar a recorrência, o custo c(i, j) e a ordem iterativa de preenchimento]

   4.4 Justificativa da correção e exemplo
       [Justificar a correção da recorrência e ilustrar com um exemplo preenchido passo a passo]

   4.5 Otimizações / reutilização de resultados (se houver)
       [Explicar cache de sugestões ou outras otimizações e seus efeitos]

5. Análise de complexidade
   [Definir as variáveis utilizadas: tamanho do texto, número de palavras distintas do dicionário, comprimentos das palavras, ocorrências desconhecidas, etc.]

   5.1 Complexidade de tempo
       - distanciaLevenshtein: [Inserir análise]
       - carregarDicionario: [Inserir análise]
       - extrairPalavras (percorrer o texto): [Inserir análise]
       - consulta ao dicionário: [Inserir análise]
       - sugerirCorrecoes (selecionar e ordenar sugestões): [Inserir análise]
       - Complexidade total: [Inserir análise]

   5.2 Complexidade de espaço
       - Tabela de Programação Dinâmica: [Inserir análise]
       - Dicionário e estruturas auxiliares: [Inserir análise]
       - Cache/reuso de sugestões (se houver): [Inserir análise]
       - Complexidade total: [Inserir análise]

6. Testes (como executar e o que cada caso verifica)
   Os casos de teste estão organizados na pasta "testes/", compostos por pares de arquivos de entrada ("testeXX_in.txt") e suas saídas esperadas ("testeXX_out.txt"). Todos os testes utilizam exclusivamente o dicionário original "br-utf8.txt" fornecido junto ao enunciado, sem alterações.

   6.1 Como executar os testes
       [Inserir comando para executar um teste individual]
       [Inserir comando para comparar com a saída esperada no Windows/PowerShell]
       [Inserir comando em lote para executar todos os testes]

       Checklist de verificação em cada saída:
       - [ ] Totais (TOTAL_PALAVRAS e TOTAL_DESCONHECIDAS)
       - [ ] Posições das palavras (linha e coluna)
       - [ ] Distâncias de Levenshtein calculadas
       - [ ] Ordem das sugestões (distância crescente e desempate lexicográfico)
       - [ ] Ausência de candidatas repetidas em cada bloco

   6.2 Descrição do que cada caso de teste verifica
       - Teste 01 (teste01_in.txt / teste01_out.txt) - Exemplo do enunciado:
         [Descrever]
       - Teste 02 (teste02_in.txt / teste02_out.txt) - Texto vazio:
         [Descrever]
       - Teste 03 (teste03_in.txt / teste03_out.txt) - Texto sem letras:
         [Descrever]
       - Teste 04 (teste04_in.txt / teste04_out.txt) - Texto inteiramente reconhecido:
         [Descrever]
       - Teste 05 (teste05_in.txt / teste05_out.txt) - Vários parágrafos e linhas vazias:
         [Descrever]
       - Teste 06 (teste06_in.txt / teste06_out.txt) - Maiúsculas e minúsculas:
         [Descrever]
       - Teste 07 (teste07_in.txt / teste07_out.txt) - Palavras acentuadas:
         [Descrever]
       - Teste 08 (teste08_in.txt / teste08_out.txt) - Pontuação junto às palavras:
         [Descrever]
       - Teste 09 (teste09_in.txt / teste09_out.txt) - Números, hífens e apóstrofos como separadores:
         [Descrever]
       - Teste 10 (teste10_in.txt / teste10_out.txt) - Espaços e tabulações:
         [Descrever]
       - Teste 11 (teste11_in.txt / teste11_out.txt) - Palavra desconhecida repetida (mesma linha e linhas diferentes):
         [Descrever]
       - Teste 12 (teste12_in.txt / teste12_out.txt) - Inserção, remoção e substituição:
         [Descrever]
       - Teste 13 (teste13_in.txt / teste13_out.txt) - Combinação de operações:
         [Descrever]
       - Teste 14 (teste14_in.txt / teste14_out.txt) - Empates entre mais de três candidatas:
         [Descrever]

7. Uso de ferramentas de IA
   - Ferramentas usadas: [Listar ou informar que não houve uso]
   - Como foram aplicadas (código, testes, README, slides, etc.): [Descrever]