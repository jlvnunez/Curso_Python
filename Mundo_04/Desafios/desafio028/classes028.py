
from rich import print
class Termostato:
    def __init__(self):
        self.__temperatura=24

    @property
    def tempertura(self):
        return self.__temperatura


    @tempertura.setter
    def temperatura(self,valor):
        if valor % 0.5 != 0:
            raise ValueError(f"Temperatura de [bold red]{valor} é Inválida!![/bold red]")
        if valor < 16:
            self.__temperatura = 16
        elif valor >30:
            self.__temperatura =30   
        else:
            self.__temperatura = valor   

    @property
    def ftempertura(self):
        return f"{self.__temperatura}{chr(176)}C"  


            
         