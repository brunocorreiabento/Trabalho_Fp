# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: ...  (Preenche aqui o nome do grupo (tipo P17X))


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não é preciso instalar nada. O programa usa só a biblioteca standard do
Python 3.


## Executar o programa

    python3 prog.py [ficheiro_voos] [ficheiro_promocoes]

Sem argumentos usa o voos.txt e o promocoes.txt da pasta atual. Exemplo:

    python3 prog.py voos.txt promocoes.txt

O programa mostra um menu e o utilizador escolhe pelo número:

    1. Consultar voos
    2. Adicionar voo à reserva
    3. Ver reserva
    4. Pagar
    0. Sair e guardar

Os descontos de promocoes.txt não têm opção no menu. Aplicam-se
automaticamente na reserva e na fatura.


## Funcionalidades

Ler os ficheiros: o programa lê os voos e as promoções para dicionários.
Linhas com dados inválidos são ignoradas com um aviso. Se o ficheiro de voos
não existir, o programa diz isso e termina. Se faltar o de promoções, continua
sem descontos.

Consultar voos: filtros opcionais por origem, destino, data de partida, preço
máximo e só voos com lugares disponíveis. Os voos aparecem ordenados por data.

Adicionar à reserva: pede o código e o número de lugares. Verifica se o voo
existe, se o número é inteiro e positivo e se há lugares suficientes (contando
com o que já estava na reserva para esse voo).

Ver reserva: mostra cada voo com lugares, preço, subtotal, desconto e total, e
o total a pagar.

Pagar: mostra a reserva, pede confirmação, imprime a fatura (a mesma tabela
ordenada por data), retira os lugares pagos dos voos e esvazia a reserva.

Sair e guardar: grava os lugares atualizados no ficheiro original, ou noutro
que o utilizador indicar, com o mesmo formato.


## Casos de teste

1. Consultar voos com origem LIS e só com lugares: só aparecem voos de LIS.
2. Adicionar TP1702 com 3 lugares e depois com 20: o segundo é recusado, porque
   só há 18 lugares.
3. Adicionar um voo que não existe, e escrever "abc" como número de lugares:
   mensagem de erro e volta ao menu.
4. Reserva com TP1702 (3 lugares, 10% de desconto no Funchal) e TP1820
   (2 lugares, 15% nos Açores): o total deve ser 374.60 €.
5. Pagar e voltar a consultar: a reserva fica vazia e os voos têm menos lugares.
6. Sair e guardar, e abrir o programa outra vez: os lugares continuam
   atualizados.
