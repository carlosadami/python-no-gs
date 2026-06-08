import json
from datetime import datetime

ARQUIVO = "dados.json"

def carregar_dados():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {
            "satelites": [],
            "missoes": []
        }

def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4)

def cadastrar_satelite(dados):
    nome = input("Nome do satélite: ")
    pais = input("País de origem: ")
    altitude = float(input("Altitude (km): "))

    satelite = {
        "nome": nome,
        "pais": pais,
        "altitude": altitude
    }

    dados["satelites"].append(satelite)
    salvar_dados(dados)

    print("\nSatélite cadastrado com sucesso!")

def cadastrar_missao(dados):
    nome = input("Nome da missão: ")
    destino = input("Destino: ")
    ano = int(input("Ano: "))

    missao = {
        "nome": nome,
        "destino": destino,
        "ano": ano
    }

    dados["missoes"].append(missao)
    salvar_dados(dados)

    print("\nMissão registrada!")

def listar_satelites(dados):
    print("\nSATÉLITES CADASTRADOS\n")

    for s in dados["satelites"]:
        print(f"Nome: {s['nome']}")
        print(f"País: {s['pais']}")
        print(f"Altitude: {s['altitude']} km")
        print("-"*30)

def listar_missoes(dados):
    print("\nMISSÕES ESPACIAIS\n")

    for m in dados["missoes"]:
        print(f"Missão: {m['nome']}")
        print(f"Destino: {m['destino']}")
        print(f"Ano: {m['ano']}")
        print("-"*30)

def relatorio(dados):

    total_satelites = len(dados["satelites"])
    total_missoes = len(dados["missoes"])

    print("\nRELATÓRIO GERAL")
    print("="*40)
    print(f"Satélites cadastrados: {total_satelites}")
    print(f"Missões registradas: {total_missoes}")

    if total_satelites > 0:
        media = sum(
            s["altitude"]
            for s in dados["satelites"]
        ) / total_satelites

        print(f"Altitude média: {media:.2f} km")

    print("="*40)

def menu():

    dados = carregar_dados()

    while True:

        print("""
=====================================
 SISTEMA DE MISSÕES ESPACIAIS
=====================================

1 - Cadastrar Satélite
2 - Cadastrar Missão
3 - Listar Satélites
4 - Listar Missões
5 - Relatório
0 - Sair

=====================================
""")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_satelite(dados)

        elif opcao == "2":
            cadastrar_missao(dados)

        elif opcao == "3":
            listar_satelites(dados)

        elif opcao == "4":
            listar_missoes(dados)

        elif opcao == "5":
            relatorio(dados)

        elif opcao == "0":
            print("\nEncerrando sistema...")
            break

        else:
            print("Opção inválida!")

menu()