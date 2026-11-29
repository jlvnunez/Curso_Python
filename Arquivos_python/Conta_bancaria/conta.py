import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_DADOS = os.path.join(BASE_DIR, "contas_bancarias.json")


def formatar_moeda(valor):
    return f" R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_valor_monetario(mensagem):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print(" Entrada inválida! Digite apenas números (ex: 150.50 ou 150,50).")


def ler_pin(mensagem=" Digite o PIN de 4 dígitos: "):
    while True:
        pin = input(mensagem).strip()
        if pin.isdigit() and len(pin) == 4:
            return pin
        print(" O PIN deve conter exatamente 4 números.")


class ContaBancaria:
    def __init__(self, titular, pin, saldo=0.0, limite=500.0, extrato=None):
        self.titular = titular
        self.pin = str(pin)
        self.saldo = float(saldo)
        self.limite = float(limite)
        if extrato is not None:
            self.extrato = extrato
        else:
            self.extrato = []
            if self.saldo > 0:
                self.extrato.append(f" Saldo inicial: {formatar_moeda(self.saldo)}")

    def verificar_pin(self, pin_digitado):
        return self.pin == str(pin_digitado).strip()

    def saldo_disponivel(self):
        return self.saldo + self.limite

    def depositar(self, valor):
        if valor <= 0:
            print(" O depósito deve ser maior que zero.")
            return False
        self.saldo += valor
        self.extrato.append(f" Depósito: +{formatar_moeda(valor)}")
        print(f" Depositado: {formatar_moeda(valor)}")
        print(f" Novo saldo: {formatar_moeda(self.saldo)}")
        return True

    def sacar(self, valor):
        if valor <= 0:
            print(" O saque deve ser maior que zero.")
            return False
        if valor > self.saldo_disponivel():
            print(" Saldo e limite insuficientes.")
            return False
        self.saldo -= valor
        self.extrato.append(f"Saque: -{formatar_moeda(valor)}")
        print(f" Sacado: {formatar_moeda(valor)}")
        print(f" Novo saldo: {formatar_moeda(self.saldo)}")
        return True

    def transferir(self, valor, conta_destino):
        if valor <= 0:
            print(" A transferência deve ser maior que zero.")
            return False
        if valor > self.saldo_disponivel():
            print(" Saldo e limite insuficientes para transferência.")
            return False
        self.saldo -= valor
        conta_destino.saldo += valor
        self.extrato.append(f"Transferência para {conta_destino.titular}: -{formatar_moeda(valor)}")
        conta_destino.extrato.append(f"Transferência de {self.titular}: +{formatar_moeda(valor)}")
        print(f"Transferido: {formatar_moeda(valor)} para {conta_destino.titular}")
        print(f"Novo saldo: {formatar_moeda(self.saldo)}")
        return True

    def aplicar_rendimento(self, taxa_percentual=0.5):
        if self.saldo <= 0:
            print("Não há saldo positivo para aplicar rendimento.")
            return False
        ganho = self.saldo * (taxa_percentual / 100)
        self.saldo += ganho
        self.extrato.append(f"Rendimento ({taxa_percentual}%): +{formatar_moeda(ganho)}")
        print(f"Rendimento aplicado: {formatar_moeda(ganho)}")
        print(f"Novo saldo: {formatar_moeda(self.saldo)}")
        return True

    def gerar_texto_extrato(self):
        linhas = [
            f"====== EXTRATO: {self.titular.upper()} ======",
            f"Data de emissão: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            "-" * 38
        ]
        if not self.extrato:
            linhas.append(" Nenhuma movimentação registrada.")
        else:
            linhas.extend(self.extrato)
        linhas.extend([
            "-" * 38,
            f"Saldo atual: {formatar_moeda(self.saldo)}",
            f"Limite especial: {formatar_moeda(self.limite)}",
            f"Total disponível: {formatar_moeda(self.saldo_disponivel())}",
            "=" * 38
        ])
        return "\n".join(linhas)

    def exibir_extrato(self):
        print(" \n" + self.gerar_texto_extrato() + "\n")

    def salvar_extrato_txt(self):
        nome_arquivo = os.path.join(BASE_DIR, f" extrato_{self.titular.lower().replace(' ', '_')}.txt")
        try:
            with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                arquivo.write(self.gerar_texto_extrato())
            print(f" Extrato salvo com sucesso no arquivo {nome_arquivo}!")
        except OSError as erro:
            print(f" Erro ao salvar o arquivo: {erro}")

    def para_dicionario(self):
        return {
            "titular": self.titular,
            "pin": self.pin,
            "saldo": self.saldo,
            "limite": self.limite,
            "extrato": self.extrato
        }

    @classmethod
    def de_dicionario(cls, dados):
        return cls(
            titular=dados["titular"],
            pin=dados["pin"],
            saldo=dados["saldo"],
            limite=dados["limite"],
            extrato=dados["extrato"]
        )


def salvar_contas(contas):
    dados = {chave: conta.para_dicionario() for chave, conta in contas.items()}
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
    except OSError as erro:
        print(f" Erro ao atualizar {ARQUIVO_DADOS}: {erro}")


def carregar_contas():
    if not os.path.exists(ARQUIVO_DADOS):
        contas_iniciais = {
            "joao": ContaBancaria("Joao", pin="1234", saldo=1000.0, limite=500.0),
            "maria": ContaBancaria("Maria", pin="4321", saldo=500.0, limite=300.0)
        }
        salvar_contas(contas_iniciais)
        return contas_iniciais
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        return {chave: ContaBancaria.de_dicionario(info) for chave, info in dados.items()}
    except Exception as erro:
        print(f" Aviso: não foi possível ler {ARQUIVO_DADOS} ({erro}). Usando contas padrão.")
        return {
            "joao": ContaBancaria("Joao", pin="1234", saldo=1000.0, limite=500.0),
            "maria": ContaBancaria("Maria", pin="4321", saldo=500.0, limite=300.0)
        }


def cadastrar_nova_conta(contas):
    nome = input(" Nome do novo titular: ").strip()
    if not nome:
        print(" O nome não pode ficar vazio.")
        return None
    if nome.lower() in contas:
        print("Já existe uma conta com esse nome.")
        return None
    pin = ler_pin(" Crie um PIN de 4 dígitos: ")
    saldo_ini = ler_valor_monetario("Saldo inicial: R$ ")
    limite_ini = ler_valor_monetario(" Limite de cheque especial: R$ ")
    nova_conta = ContaBancaria(nome, pin=pin, saldo=saldo_ini, limite=limite_ini)
    contas[nome.lower()] = nova_conta
    salvar_contas(contas)
    print(f" Conta de {nome} criada e salva com sucesso!")
    return nova_conta


def autenticar_usuario(contas):
    print("\n--- ACESSO AO SISTEMA BANCÁRIO ---")
    print(" Contas cadastradas:", ", ".join(c.titular for c in contas.values()))
    nome = input(" Digite o nome do titular (ou novo para cadastrar): ").strip().lower()
    if nome == "novo":
        return cadastrar_nova_conta(contas)
    if nome not in contas:
        print(" Conta não encontrada.")
        return None
    conta = contas[nome]
    for tentativas in range(3, 0, -1):
        pin = input(f" Digite o PIN de {conta.titular} ({tentativas} tentativa(s)): ").strip()
        if conta.verificar_pin(pin):
            print(f" Acesso liberado! Bem-vindo(a), {conta.titular}.")
            return conta
        print(" PIN incorreto.")
    print(" Número máximo de tentativas excedido.")
    return None


def iniciar_sistema():
    print(" Iniciando sistema bancário...")
    contas = carregar_contas()
    conta_atual = None
    while conta_atual is None:
        conta_atual = autenticar_usuario(contas)

    while True:
        print(f"\n=== CONTA ATIVA: {conta_atual.titular.upper()} ===")
        print(" 1 - Depositar")
        print(" 2 - Sacar (requer PIN)")
        print(" 3 - Transferir para outra conta (requer PIN)")
        print(" 4 - Aplicar rendimento (0,5%)")
        print(" 5 - Ver extrato e saldo")
        print(" 6 - Salvar extrato em arquivo (.txt)")
        print(" 7 - Cadastrar nova conta")
        print(" 8 - Trocar de conta")
        print(" 0 - Sair")
        opcao = input(" Escolha uma opção: ").strip()
        if opcao == "1":
            valor = ler_valor_monetario(" Valor do depósito: R$ ")
            if conta_atual.depositar(valor):
                salvar_contas(contas)
        elif opcao == "2":
            pin = input(" Confirme seu PIN: ").strip()
            if conta_atual.verificar_pin(pin):
                valor = ler_valor_monetario("Valor do saque: R$ ")
                if conta_atual.sacar(valor):
                    salvar_contas(contas)
            else:
                print(" PIN incorreto. Operação cancelada.")
        elif opcao == "3":
            nome_destino = input(" Nome do titular de destino: ").strip().lower()
            if nome_destino not in contas:
                print(" Conta de destino não encontrada.")
            elif contas[nome_destino] == conta_atual:
                print(" Você não pode transferir para a mesma conta.")
            else:
                pin = input(" Confirme seu PIN: ").strip()
                if conta_atual.verificar_pin(pin):
                    valor = ler_valor_monetario(" Valor da transferência: R$ ")
                    if conta_atual.transferir(valor, contas[nome_destino]):
                        salvar_contas(contas)
                else:
                    print(" PIN incorreto. Operação cancelada.")
        elif opcao == "4":
            if conta_atual.aplicar_rendimento(0.5):
                salvar_contas(contas)
        elif opcao == "5":
            conta_atual.exibir_extrato()
        elif opcao == "6":
            conta_atual.salvar_extrato_txt()
        elif opcao == "7":
            cadastrar_nova_conta(contas)
        elif opcao == "8":
            nova_sessao = autenticar_usuario(contas)
            if nova_sessao:
                conta_atual = nova_sessao
        elif opcao == "0":
            salvar_contas(contas)
            print(" Dados salvos. Encerrando o sistema!")
            break
        else:
            print(" Opção inválida. Digite um número de 0 a 8.")


if __name__ == "__main__":
    iniciar_sistema()


  