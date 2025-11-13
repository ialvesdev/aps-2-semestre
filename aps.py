import time
import os

alfup = ["A", "B", "C", "D","E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T","U", "V", "W", "X", "Y", "Z"]
alf = ["a","b", "c", "d","e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
nums = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def criptografar(frase):
    mensagem_cripto = ""
    for letra in frase:
        if letra in alfup:
            pos = alfup.index(letra)
            nova_pos = (pos + 3) % 26
            letra_cripto = alfup[nova_pos]
            mensagem_cripto += letra_cripto
        elif letra in alf:
            pos = alf.index(letra)
            nova_pos = (pos + 3) % 26
            letra_cripto = alf[nova_pos]
            mensagem_cripto += letra_cripto
        elif letra in nums:
            pos = nums.index(letra)
            nova_pos = (pos + 3) % 10
            letra_cripto = nums[nova_pos]
            mensagem_cripto += letra_cripto
        else:
            mensagem_cripto += letra
    return mensagem_cripto

def descriptografar(cripto):
    descripto = ""
    for letra in cripto:
        if letra in alfup:
            pos = alfup.index(letra)
            nova_pos = (pos - 3) % 26
            letra_descripto = alfup[nova_pos]
            descripto += letra_descripto
        elif letra in alf:
            pos = alf.index(letra)
            nova_pos = (pos - 3) % 26
            letra_descripto = alf[nova_pos]
            descripto += letra_descripto
        elif letra in nums:
            pos = nums.index(letra)
            nova_pos = (pos - 3) % 10
            letra_descripto = nums[nova_pos]
            descripto += letra_descripto
        else:
            descripto += letra
    return descripto

def menuCripto():
    while True:
        print("Menu de Criptografia")
        print("-" * 30)
        print("Escolha uma opção:")
        print("1 - Criptografar")
        print("2 - Descriptografar")
        print("3 - Voltar ao Menu Principal")
        print("-" * 30)
        escolha = input("Opção: ")

        match escolha:
            case "1":
                limpar_tela()
                frase = input("Digite a frase para criptografar: ")
                resultado = criptografar(frase)
                print("Frase criptografada:", resultado)
            case "2":
                limpar_tela()
                cripto = input("Digite a frase para descriptografar: ")
                resultado = descriptografar(cripto)
                print("Frase descriptografada:", resultado)
            case "3":
                limpar_tela()
                break
            case _:
                limpar_tela()
                print("Opção inválida. Tente novamente.")
        
        print()
        time.sleep(1)
        print("-" * 30)
        print()

def sobre():
    print("A cifra de césar é uma das técnicas de criptografia mais simples e conhecidas.")
    print("Ela é um tipo de cifra de substituição na qual cada letra do texto é substituída por outra letra que se encontra um número fixo de posições à frente no alfabeto.")
    print("Por exemplo, com uma troca de três posições, 'A' seria substituído por 'D', 'B' por 'E', e assim por diante.")
    print("Essa técnica foi nomeada em homenagem a Júlio César, que a utilizava para proteger mensagens militares.")
    print("Embora seja fácil de entender e implementar, a cifra de césar é vulnerável a ataques de força bruta e análise de frequência, tornando-a inadequada para proteger informações sensíveis nos dias de hoje.")
    print("No entanto, ela continua sendo uma ferramenta educativa valiosa para introduzir conceitos básicos de criptografia.")
    print("Desenvolvido por: Igor, Amanda, Jennyfer e Yasmin")
    print("")
    print("")
    print("Aperte ENTER para voltar ao menu")
    input()

def menuPrincipal():
    while True:
        print("Criptografia de César")
        print("-" * 30)
        print("Escolha uma opção:")
        print("1 - Menu de Criptografia")
        print("2 - Sobre")
        print("3 - Sair")
        print("-" * 30)
        escolha = input("Opção: ")

        match escolha:
            case "1":
                limpar_tela()
                menuCripto()
            case "2":
                limpar_tela()
                sobre()
            case "3":
                limpar_tela()
                print("Saindo...")
                time.sleep(1)
                break
            case _:
                limpar_tela()
                print("Opção inválida. Tente novamente.")


menuPrincipal()