from rich import print
class Diario:
    def __init__(self,senha_master="@Cev"):
        self.__segredos=[]
        self.__senha=senha_master.strip()


    def escrever(self,msg):
        if isinstance(msg,str) and len(msg) >0:
            self.__segredos.append(msg.strip())


    def ler(self,senha =None):
        if senha != self.__senha:
            raise PermissionError("Senha Inválida!!.Nao pode acessar DIARIO")
        else:
            print(f"[green]Diario Liberado![/]")
            for segredo in self.__segredos:
                print(f"- {segredo}")



    @property
    def senha(self):
        raise PermissionError(f"Ninguem tem permissao de ver a senha") 

    @senha.setter
    def senha(self,nova_senha):
        pass