# GRUPO:P12F

import sys
from datetime import datetime

FORMATO = "%Y-%m-%d %H:%M"


# Menu Inicial (reservas de voos)

def mostrar_menu():
    print("\n" + "=" * 32)
    print("RESERVAS DE VOOS".center(32))
    print("=" * 32)
    print("  1  Consultar voos")
    print("  2  Adicionar voo à reserva")
    print("  3  Ver reserva")
    print("  4  Pagar")
    print("  0  Sair e guardar")
    print("-" * 32)



# Opções do Menu Inicial (logo a seguir) para (consultar, adicionar, mostrar reserva, pagar, sair)

def consultar_voos(voos, promos):
    print("Filtros (Enter para ignorar)")
    origem = input("Origem: ").strip().upper()
    destino = input("Destino: ").strip().upper()
    data = input("Data de partida (AAAA-MM-DD): ").strip()
    preco_max = input("Preço máximo: ").strip()
    so_livres = input("Só com lugares disponíveis? (s/n): ").strip().lower() == "s"

    try:
        if data:
            data = datetime.strptime(data, "%Y-%m-%d").date()
        if preco_max:
            preco_max = float(preco_max)
    except ValueError:
        print("Data ou preço inválido.")
        return

    encontrados = 0
    print(f"\n{'Código':8}{'Origem':8}{'Destino':9}{'Partida':18}{'Preço':>9}{'Lugares':>9}{'Desconto':>10}")
    for codigo, v in sorted(voos.items(), key=lambda item: item[1]["partida"]):
        if origem and v["origem"] != origem:
            continue
        if destino and v["destino"] != destino:
            continue
        if data and v["partida"].date() != data:
            continue
        if preco_max and v["preco"] > preco_max:
            continue
        if so_livres and v["lugares"] == 0:
            continue
        if v["destino"] in promos:
            desconto = f"{promos[v['destino']]:g}%"
        else:
            desconto = "-"
        print(f"{codigo:8}{v['origem']:8}{v['destino']:9}"
              f"{v['partida'].strftime(FORMATO):18}{v['preco']:>9.2f}{v['lugares']:>9}{desconto:>10}")
        encontrados += 1
    if encontrados == 0:
        print("Nenhum voo encontrado.")


def adicionar(voos, reserva):
    codigo = input("Código do voo: ").strip().upper()
    if codigo not in voos:
        print("Esse voo não existe.")
        return
    try:
        n = int(input("Número de lugares: "))
    except ValueError:
        print("Tem de ser um número inteiro.")
        return
    total = reserva.get(codigo, 0) + n  # o que já havia na reserva mais o novo pedido
    if n <= 0:
        print("O número de lugares tem de ser positivo.")
    elif total > voos[codigo]["lugares"]:
        print(f"Não há lugares suficientes (disponíveis: {voos[codigo]['lugares']}).")
    else:
        reserva[codigo] = total
        print(f"Reserva atualizada: {total} lugar(es) no voo {codigo}.")


def mostrar(voos, reserva, promos, titulo):
    """Mostra a reserva (ou a fatura) com preços, descontos e total."""
    if not reserva:
        print("Não selecionou nenhum voo.")
        return
    print(f"\n=== {titulo} ===")
    print(f"{'Código':8}{'Origem':8}{'Destino':9}{'Partida':18}{'Lugares':>8}"
          f"{'Preço':>9}{'Subtotal':>10}{'Desconto':>10}{'Total':>9}")
    soma = 0
    for codigo in sorted(reserva, key=lambda c: voos[c]["partida"]):
        v = voos[codigo]
        subtotal, desconto, total = calcular(v, reserva[codigo], promos)
        soma += total
        print(f"{codigo:8}{v['origem']:8}{v['destino']:9}"
              f"{v['partida'].strftime(FORMATO):18}{reserva[codigo]:>8}"
              f"{v['preco']:>9.2f}{subtotal:>10.2f}{desconto:>10.2f}{total:>9.2f}")
    print(f"TOTAL: {soma:.2f} €")


def pagar(voos, reserva, promos):
    if not reserva:
        print("Ainda não realizou nenhuma reserva.")
        return
    mostrar(voos, reserva, promos, "RESERVA")
    if input("Confirma o pagamento? (s/n): ").strip().lower() != "s":
        print("Pagamento cancelado.")
        return
    mostrar(voos, reserva, promos, "FATURA")
    for codigo, n in reserva.items():
        voos[codigo]["lugares"] -= n  # os lugares pagos deixam de estar disponíveis
    reserva.clear()
    print("Pagamento efetuado.")


# Parte Principal (quais os ficheiro a ler )

def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "voos.txt"
    caminho_promos = sys.argv[2] if len(sys.argv) > 2 else "promocoes.txt"
    try:
        voos = ler_voos(caminho)
    except (FileNotFoundError, UnicodeDecodeError):
        sys.exit(f"Erro: não foi possível ler o ficheiro '{caminho}'.")
    promos = ler_promocoes(caminho_promos)
    reserva = {}  # código do voo -> lugares pedidos

    while True:
        mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            consultar_voos(voos, promos)
        elif opcao == "2":
            adicionar(voos, reserva)
        elif opcao == "3":
            mostrar(voos, reserva, promos, "RESERVA")
        elif opcao == "4":
            pagar(voos, reserva, promos)
        elif opcao == "0":
            if reserva and input("Há uma reserva por pagar. Sair mesmo assim? (s/n): ").lower() != "s":
                continue
            destino = input(f"Guardar em [{caminho}]: ").strip() or caminho
            guardar_voos(voos, destino)
            print("Guardado. Até à próxima!")
            break
        else:
            print("Opção inválida.")



# Leitura dos ficheiros e transição para dicionários

def ler_voos(caminho):
    """Lê o ficheiro de voos e devolve um dicionário: código -> dados do voo."""
    voos = {}
    with open(caminho, encoding="utf-8") as f: # "utf-8" para suportar acentos
        linhas = f.read().splitlines()
    for n, linha in enumerate(linhas[1:], start=2):  # [1:] para saltar o cabeçalho
        if linha.strip() == "": 
            continue
        campos = [c.strip() for c in linha.split(";")]
        try:
            codigo = campos[0].upper()
            voos[codigo] = {
                "origem": campos[1].upper(),
                "destino": campos[2].upper(),
                "partida": datetime.strptime(campos[3], FORMATO),
                "preco": float(campos[4]),
                "lugares": int(campos[5]),
            }
        except (ValueError, IndexError):
            print(f"Aviso: linha {n} ignorada (dados inválidos).")
    return voos


def ler_promocoes(caminho):
    """Lê as promoções e devolve um dicionário: destino -> % de desconto."""
    promos = {}
    try:
        with open(caminho, encoding="utf-8") as f:
            linhas = f.read().splitlines()
    except FileNotFoundError:
        print("Aviso: ficheiro de promoções não encontrado. Sem descontos.")
        return promos
    for linha in linhas[1:]:
        campos = linha.split(";")
        try:
            promos[campos[0].strip().upper()] = float(campos[1])
        except (ValueError, IndexError):
            pass  # linha inválida ou vazia
    return promos


def guardar_voos(voos, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("codigo;origem;destino;partida;preco;lugares\n")
        for codigo, v in voos.items():
            f.write(f"{codigo};{v['origem']};{v['destino']};"
                    f"{v['partida'].strftime(FORMATO)};{v['preco']:.2f};{v['lugares']}\n")


# ---------- Cálculos ----------

def calcular(voo, lugares, promos):
    """Devolve (subtotal, desconto, total) para um voo da reserva."""
    subtotal = voo["preco"] * lugares
    percentagem = promos.get(voo["destino"], 0)
    desconto = subtotal * percentagem / 100
    return subtotal, desconto, subtotal - desconto


# Arranque do programa (tem de ficar no fim, depois de todas as funções)

main()
