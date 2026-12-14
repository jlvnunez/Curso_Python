nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
tem_cnh = input("Você tem carteira de motorista (CNH)? (sim/não): ").lower()
tem_seguro = input("Você tem seguro? (sim/não): ").lower()

if idade >= 18 and tem_cnh == 'sim' \
    and tem_seguro == 'sim':
    print("Apto para dirigir")
else:
    print("Não está apto para dirigir")
