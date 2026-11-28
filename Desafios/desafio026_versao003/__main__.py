
from funcionarios import *
from rich import print

if __name__ == "__main__":
   
    horista = Funcionario_Horista("Joao", valor_hora=7.37, qtde_horas=220)
    horista.calcular_salario()
    horista.analisar_salario()
    print(f"Horista {horista.nome} - Salário líquido: R$ {horista.salario:.2f} referente à ({horista.horas_trabalhadas }) horas trabalhadas\n")

    mensalista = Funcionario_Mensalista("Maria", salario_base=6500)
    mensalista.calcular_salario()
    mensalista.analisar_salario()
    print(f"Mensalista {mensalista.nome} - Salário líquido: R$ {mensalista.salario:.2f}")