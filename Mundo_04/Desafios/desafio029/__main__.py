from classes029 import *
from rich import print,inspect

def main():   
    d= Diario()
    d.escrever("Essa é a primeira mensagem")
    d.escrever("Estou aprendendo Python")
    try:
     d.ler('@Cev')
    except Exception as e:
       print(f"[red]ERRO!{e}[/]") 
    

    #inspect(d,private=True)


if __name__ == "__main__":
    main()