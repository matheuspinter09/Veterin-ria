import os
import funcoes
from funcoes import Cachorro, Gato, Animal

animais = []

def cadastrar_animal():
    print("\n=== Cadastro de Animal ===")
    print("1. Cachorro")
    print("2. Gato")
    opcao = input("Escolha a Raça do animal: ")

    os.system ("cls")

    nome = input("Digite o nome do animal: ")
    peso = float(input("Digite o peso do animal (kg): "))

    os.system ("cls")

    if opcao == "1":
        animais.append(Cachorro(nome, peso))
    elif opcao == "2":
        animais.append(Gato(nome, peso))
    else:
        print("Opção inválida")

    os.system ("cls")
   


def listar_animais():
    print("\n=== Lista de Animais ===")
    if not animais:
        print("Nenhuma animal foi cadastrado...")
    else:
        for i, animal in enumerate(animais):
            print(f"{i+1}. {animal}")


def atualizar_animal():
    listar_animais()
    if not animais:
        return

    try:
        indice = int(input("Digite o número do animal que deseja atualizar: ")) - 1
        if 0 <= indice < len(animais):
            nome = input("Novo nome: ")
            peso = float(input("Novo peso (kg): "))
            animais[indice].nome = nome
            animais[indice].peso = peso
            print("Cadastro Atualizado")
            os.system ("cls")
        else:
            print("Número inválido.")
    except ValueError:
        print("Entrada inválida.")


def menu():
    while True:
        print("\n=== Clínica Veterinária ===")
        print("1. Cadastrar Animal")
        print("2. Listar Animais")
        print("3. Atualizar Cadastro")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        os.system ("cls")

        if opcao == "1":
            cadastrar_animal()
        elif opcao == "2":
            listar_animais()
        elif opcao == "3":
            atualizar_animal()
        elif opcao == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida, tente novamente.")

menu()