from No import No

class Lista:

    def __init__(self):
        self.inicio = None # cria a lista

    def imprimir(self):
        print("------------------")
        print("Lista Encadeada por ordem de chegada")
        if self.inicio is None:
            print("Lista Vazia!")
        else:
            aux = self.inicio # criação de lista
            while aux: 
                print( aux.dado )
                aux = aux.prox # avança para o próximo nó

    def add(self, valor):
        nodo = No(valor)
        if self.inicio == None:
            self.inicio = nodo
        else:
            aux = self.inicio
            while aux.prox:
                aux = aux.prox
            aux.prox = nodo
        self.imprimir()
    
    def remover(self, valor):
        self.valor = valor
        if self.valor == None:
            print("Lista Vazia!")
        else:
            removeu = False
            if valor == self.inicio.dado:
                self.inicio = self.inicio.prox
                removeu = True
            else:
                ant = aux
                aux = aux.prox
        if removeu:
            print(valor, "removido")
        else:
            print(valor, "não encontrado")
        
        self.imprimir()

#---------------------+
# Lista Encadeada 
# por ordem de chegada
# Representação Visual:
# inicio → [dado1] → [dado2] → [dado3] → None
#
# Tabela de Estado:
#+-----------+---------+
#| Posição   | Valor   |
#+===========+=========+
#| 1         | João    |
#+-----------+---------+
#| 2         | Carlos  |
#+-----------+---------+
#| 3         | Fernando|
#+-----------+---------+
#| ...       | ...     |
#+-----------+---------+

# Lógica de Travessia (exemplo para add/imprimir):
# aux = inicio
# while aux:
#     # processa aux.dado
#     aux = aux.prox  # avança para próximo nó
        
