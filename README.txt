GRUPO P12F - Reservas de voos

COMO CORRER

Colocar na mesma pasta o prog.py, o voos.txt e o promocoes.txt e correr:

    python3 prog.py

FORMATO DOS FICHEIROS

voos.txt (a primeira linha é o cabeçalho e é ignorada):

    codigo;origem;destino;partida;preco;lugares
    TP123;LIS;OPO;2026-12-10 14:30;59.90;120

promocoes.txt (percentagem de desconto por destino):

    destino;desconto
    OPO;10

Se o promocoes.txt não existir, o programa corre sem descontos.

MENU

    1  Consultar voos
    2  Adicionar voo à reserva
    3  Ver reserva
    4  Pagar
    5  Remover voo da reserva   (extra)
    0  Sair e guardar

FUNCIONALIDADES EXTRA

1) Remover voo da reserva (opção 5)

Permite corrigir a reserva antes de pagar. Pede o código de um voo que já
esteja na reserva e o número de lugares a tirar. Se se carregar só em Enter,
o voo sai da reserva por completo.


2) Fatura guardada em ficheiro (opção 4)

Quando o pagamento é confirmado, além de mostrar a fatura no ecrã, o programa
acrescenta-a ao ficheiro faturas.txt (criado na pasta do programa se ainda não
existir). Cada fatura traz a data e hora do pagamento, uma linha por voo com
subtotal, desconto e total, e o total final. As faturas anteriores não são
apagadas.


3) Ordenar a consulta por data ou por preço (opção 1)

Depois dos filtros, a consulta pergunta como ordenar os resultados: "d" para
data de partida ou "p" para preço (do mais barato para o mais caro). Com Enter
ou qualquer outra resposta ordena por data, que é o comportamento normal.
