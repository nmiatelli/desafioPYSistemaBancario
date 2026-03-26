from abc import ABC, abstractclasstmethod, abstractproperty
from datetime import datetime

# CLIENTE
class Cliente():

    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    # chama o método registrar que está na classe Transacao
    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)
    
    # adiciona ao array "contas", a conta recebida por parâmetro
    def adicionar_conta(self, conta):
        self.contas.append(conta)


# PESSOA FISICA
class PessoaFisica(Cliente):

    def __init__(self, nome, data_nascimento, cpf, endereco):
        # construtor classe pai com atributo dela
        super.__init__(endereco)
        self.nome = nome      
        self.data_nascimento = data_nascimento
        self.cpf = cpf  
    

# CONTA
class Conta():

    def __init__(self, saldo, numero, agencia, cliente, historico):
        
        # atributos PRIVADOs
        self._saldo = 0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    
    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(cliente, numero)

    @property
    def saldo(self):
        return self._saldo
       
    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente   

    @property
    def historico(self):
        return self._historico    


    # MÉTODOS
    def sacar(self, valor):
        saldo = self.saldo
        excedeu_saldo = valor > saldo

        if excedeu_saldo:
            print("\n@@@ Operação falhou! Você não tem saldo suficiente. @@@")

        elif valor > 0:
            self.saldo -= valor
            print("\n=== Saque realizado com sucesso!===")  
            return True  

        # caso seja informado um valor negativo
        else: 
            print("\n@@@ Operação falhou! O valor informado é inválido!@@@")

        return False    
    
    def depositar(self, valor):
        
        if valor > 0:
            self._saldo += valor
            print("\n=== Depósito realizado com sucesso! ===")
        
        else:
            print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
            return False
        
        return True


# CONTA CORRENTE
class ContaCorrente(Conta):

    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
    
    def sacar(self, valor):

        # tras o numero de saques feitos, apos mapear a lista de transacoes dentro de historico
        numero_saques = len (

            # verifica o historico da conta e "separa" as de nome Saque
            [transacao for transacao in self.historico.transacoes 
            if transacao["tipo"] == Saque.__name__] 
            # poder ser " == Saque"
        )

        excedeu_limite = valor > self.limite
        excedeu_saques = numero_saques >= self.limite_saques

        if excedeu_limite:
            print("\n@@@ Operação falhou! O valor do saque excede o limite. @@@")
        
        elif excedeu_saques:
            print("\n@@ Operação falou! O número de máximo de saques foi atingido. @@@")
        
        else:
            # se nenhuma das condicoes acontecerem, ele chama o sacar da classe pai
            return  super().sacar(valor)

        return False      

        # representação "física" da classe
        def __str__(self):
            return f"""\
                Agência:\t{self.agencia}
                C/C:\t\t{self.numero}
                Titular:\t{self.cliente.nome}
            """



# HISTORICO
class Historico:

    # instacia a lista de transacoes
    def __init__(self):
        self.transacoes = [ ]

    #propriedade para acessar o valor do atributo privado 
    @property
    def transacoes(self):
        return self.transacoes

    # recebe uma transacao, adiciona à lista em forma de dicionario
    def adicionar_transacao(self, transacao):
        self._transacoes.append(
            {
                "tipo": transacao._class.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%s"),
            }
        )


# INTERFACE DE TRANSACAO
class Transacao(ABC):

    @property
    @abstractproperty
    def valor(self):
        pass

    @abstractclasstmethod
    def registrar(self, conta):
        pass



# SAQUE HERDA TRANSACAO
class Saque(Transacao):

    def __init__ (self, valor):
        self._valor = valor
    
    # acesso ao valor através da property
    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):

        # chama o sacar da conta, e armazena se a operação deu certo ou não
        sucesso_transacao = conta.sacar(self.valor)

        # se o saque deu true, adiciona a transacao na lista de historico
        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)



# DEPOSITO
class Deposito(Transacao):

    def __init__ (self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):

        # chama o sacar da conta, e armazena se a operação deu certo ou não
        sucesso_transacao = conta.depositar(self.valor)

        # se o saque deu true, adiciona a transacao na lista de historico
        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)




