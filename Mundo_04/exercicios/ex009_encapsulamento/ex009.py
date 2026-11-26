
class Avaliacao:
    def __init__(self,nome,disciplina,nota=0):
        self.nome=nome
        self.disciplina=disciplina
        self._nota= nota #Atributo protected (#)
    
    #metodos acessores
    def get_nota(self):   #metodo Getter 
        return self._nota

    def set_nota(self,valor): #metodo Setter
        if 0 <= valor <= 10: 
          self._nota = valor
        else:
            print("NOTA INVALIDA!!!")   




        