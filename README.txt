# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para testarem e avaliarem o trabalho.

GRUPO: P12F


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

O programa só usa módulos que já vêm com o Python (sys e datetime), por isso
não é preciso instalar nada. Basta ter o Python 3 e colocar na mesma pasta os
ficheiros prog.py, voos.txt e promocoes.txt.


## Executar o programa

    python3 prog.py

Por defeito lê os ficheiros voos.txt e promocoes.txt da pasta onde se corre o
programa. Também se podem indicar outros ficheiros como argumentos, o primeiro
para os voos e o segundo para as promoções:

    python3 prog.py outros_voos.txt outras_promocoes.txt

Formato do voos.txt (a primeira linha é o cabeçalho e é ignorada):

    codigo;origem;destino;partida;preco;lugares
    TP123;LIS;OPO;2026-12-10 14:30;59.90;120

Formato do promocoes.txt (percentagem de desconto por destino):

    destino;desconto
    OPO;10

Se o ficheiro de promoções não existir, o programa avisa e corre sem
descontos. Se o ficheiro de voos não existir ou não puder ser lido, o programa
termina com uma mensagem de erro. Linhas do voos.txt com dados inválidos são
ignoradas, com um aviso que indica o número da linha.

Menu do programa:

    1  Consultar voos
    2  Adicionar voo à reserva
    3  Ver reserva
    4  Pagar
    5  Remover voo da reserva (extra)
    0  Sair e guardar


## Funcionalidades base

Consultar voos (opção 1): pede filtros por origem, destino, data de partida,
preço máximo e só voos com lugares livres. Cada filtro pode ficar em branco
com Enter para ser ignorado. Os voos aparecem numa tabela, com o desconto da
promoção quando o destino tem uma.

Adicionar voo à reserva (opção 2): pede o código do voo e o número de lugares.
Verifica se o voo existe, se o número é inteiro e positivo e se há lugares
suficientes, contando também com o que já estava na reserva para esse voo.

Ver reserva (opção 3): mostra cada voo reservado com lugares, preço,
subtotal, desconto e total, e o total final da reserva.

Pagar (opção 4): mostra a reserva, pede confirmação, mostra a fatura e
retira os lugares pagos aos voos. A reserva fica vazia depois do pagamento.

Sair e guardar (opção 0): avisa se ainda houver uma reserva por pagar e
guarda os voos, já com os lugares atualizados, no ficheiro indicado (por
defeito o mesmo que foi lido).

Promoções: os descontos por destino lidos do promocoes.txt são aplicados na
consulta, na reserva e na fatura.


## Funcionalidades extra

1) Remover voo da reserva (opção 5). Pede o código de um voo que esteja na
reserva e o número de lugares a tirar. Se se carregar só em Enter, o voo sai
da reserva por completo.

2) Fatura guardada em ficheiro. Quando o pagamento é confirmado, a fatura é
também acrescentada ao ficheiro faturas.txt, que é criado se ainda não
existir. Cada fatura tem a data e hora do pagamento, uma linha por voo com
subtotal, desconto e total, e o total final. As faturas anteriores não são
apagadas.

3) Ordenar a consulta. Depois dos filtros, a consulta pergunta se se quer
ordenar por data (d) ou por preço (p). Com Enter ou qualquer outra resposta
ordena por data.


## Casos de teste

Os exemplos usam um código de voo que exista no voos.txt.

Consulta e filtros
- Opção 1 sem filtros (só Enter): aparecem todos os voos por ordem de data.
- Opção 1 com origem em minúsculas: o resultado é o mesmo que em maiúsculas.
- Opção 1 com uma data escrita noutro formato (por exemplo 10/12/2026):
  aparece "Data ou preço inválido." e volta ao menu.
- Opção 1 com um filtro que nenhum voo cumpre: aparece "Nenhum voo encontrado.".
- Opção 1 respondendo "p" à ordenação: os voos aparecem do mais barato para o
  mais caro. Respondendo "d" ou Enter, aparecem por data.

Reserva
- Opção 2 com um código que não existe: "Esse voo não existe.".
- Opção 2 com "abc", 0 ou um número negativo nos lugares: mensagem de erro e a
  reserva não muda.
- Opção 2 com mais lugares do que os disponíveis: mensagem com os lugares
  livres. Repetir a opção 2 para o mesmo voo e somar mais lugares do que os
  livres também é recusado.
- Opção 3 com a reserva vazia: "Não selecionou nenhum voo.".
- Opção 5 com um código que não está na reserva, ou com mais lugares do que
  os reservados: mensagem de erro e nada muda.
- Opção 5 com Enter no número de lugares: o voo sai da reserva.

Pagamento
- Opção 4 com a reserva vazia: "Ainda não realizou nenhuma reserva.".
- Opção 4 respondendo "n": o pagamento é cancelado, a reserva mantém-se e
  nada é escrito no faturas.txt.
- Opção 4 respondendo "s": aparece a fatura, os lugares do voo diminuem (ver
  com a opção 1) e a fatura fica no fim do faturas.txt. Repetir com outra
  reserva e confirmar que as duas faturas ficam no ficheiro.
- Voo cujo destino tem promoção no promocoes.txt: o desconto aparece na
  consulta, na reserva e na fatura, e o total é o subtotal menos o desconto.

Ficheiros e saída
- Apagar ou mudar o nome do promocoes.txt: o programa avisa e corre sem
  descontos.
- Mudar o nome do voos.txt: o programa termina com "Erro: não foi possível ler
  o ficheiro".
- Pôr no voos.txt uma linha com um preço que não é número: essa linha é
  ignorada, com um aviso, e as outras funcionam.
- Opção 0 com uma reserva por pagar: pergunta se se quer mesmo sair. Com
  "n" volta ao menu.
- Pagar uma reserva, sair com a opção 0 e voltar a correr o programa: os
  lugares pagos continuam descontados no voos.txt.
