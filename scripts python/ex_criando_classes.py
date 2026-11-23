# POO (Programação Orientada a Objetos) em Python
# Este exemplo mostra como criar uma classe, criar objetos
# e usar métodos para trabalhar com dados.

# 1. Definir uma classe (molde)
class Carro:
    # Atributo de classe (compartilhado por todos os objetos)
    marca = "Toyota"

    # Construtor (executa quando um novo objeto é criado)
    def __init__(self, modelo, cor):
        self.modelo = modelo      # atributo de instância
        self.cor = cor            # atributo de instância
        self.velocidade = 0       # atributo de instância

    # Método para alterar a velocidade
    def acelerar(self, valor):
        self.velocidade += valor
        print(f"{self.modelo} agora está a {self.velocidade} km/h")

    # Método para mostrar informações
    def info(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}, Cor: {self.cor}, Velocidade: {self.velocidade} km/h"


# 2. Criar objetos (instâncias da classe)
carro1 = Carro("Corolla", "Azul")
carro2 = Carro("Civic", "Vermelho")

# 3. Usar os métodos
carro1.acelerar(20)  # velocidade do carro1 aumenta em 20
carro2.acelerar(30)  # velocidade do carro2 aumenta em 30

# 4. Acessar atributos
print(carro1.marca)   # atributo de classe (igual para todos os objetos)
print(carro1.modelo)  # atributo de instância (único para cada objeto)

# 5. Chamar o método info()
print(carro1.info())
print(carro2.info())

# Saída esperada:
# Corolla agora está a 20 km/h
# Civic agora está a 30 km/h
# Toyota
# Corolla
# Marca: Toyota, Modelo: Corolla, Cor: Azul, Velocidade: 20 km/h
# Marca: Toyota, Modelo: Civic, Cor: Vermelho, Velocidade: 30 km/h

# A POO nos ajuda a organizar o código, torná-lo reutilizável e mais fácil de manter.
# POO (Programação Orientada a Objetos) em Python
# Este exemplo mostra como criar uma classe, criar objetos
# e usar métodos para trabalhar com dados.

# 1. Definir uma classe (molde)
class Carro:
    # Atributo de classe (compartilhado por todos os objetos)
    marca = "Toyota"

    # Construtor (executa quando um novo objeto é criado)
    def __init__(self, modelo, cor):
        self.modelo = modelo      # atributo de instância
        self.cor = cor            # atributo de instância
        self.velocidade = 0       # atributo de instância

    # Método para alterar a velocidade
    def acelerar(self, valor):
        self.velocidade += valor
        print(f"{self.modelo} agora está a {self.velocidade} km/h")

    # Método para mostrar informações
    def info(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}, Cor: {self.cor}, Velocidade: {self.velocidade} km/h"


# 2. Criar objetos (instâncias da classe)
carro1 = Carro("Corolla", "Azul")
carro2 = Carro("Civic", "Vermelho")

# 3. Usar os métodos
carro1.acelerar(20)  # velocidade do carro1 aumenta em 20
carro2.acelerar(30)  # velocidade do carro2 aumenta em 30

# 4. Acessar atributos
print(carro1.marca)   # atributo de classe (igual para todos os objetos)
print(carro1.modelo)  # atributo de instância (único para cada objeto)

# 5. Chamar o método info()
print(carro1.info())
print(carro2.info())

# Saída esperada:
# Corolla agora está a 20 km/h
# Civic agora está a 30 km/h
# Toyota
# Corolla
# Marca: Toyota, Modelo: Corolla, Cor: Azul, Velocidade: 20 km/h
# Marca: Toyota, Modelo: Civic, Cor: Vermelho, Velocidade: 30 km/h

# A POO nos ajuda a organizar o código, torná-lo reutilizável e mais fácil de manter.
