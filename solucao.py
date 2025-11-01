from typing import Iterable, Set, Tuple

class Nodo:
    """
    Implemente a classe Nodo com os atributos descritos na funcao init
    """
    def __init__(self, estado: str, pai: 'Nodo' = None, acao: str = None, custo: int = 0):
        """
        Inicializa o nodo com os atributos recebidos
        :param estado:str, representacao do estado do 8-puzzle
        :param pai:Nodo, referencia ao nodo pai, (None no caso do nó raiz)
        :param acao:str, acao a partir do pai que leva a este nodo (None no caso do nó raiz)
        :param custo:int, custo do caminho da raiz até este nó
        """
        self.estado = estado
        self.pai = pai
        self.acao = acao
        self.custo = custo
    
    def __eq__(self, other):
        """
        Função de teste de igualdade entre dois nós.
        """
        if not isinstance(other, Nodo):
            return False
        return (self.estado == other.estado and 
                self.pai == other.pai and 
                self.acao == other.acao and 
                self.custo == other.custo)
    
    def __hash__(self):
        """
        Função que retorna o hash do nó
        """
        return hash((self.estado, self.pai, self.acao, self.custo))


def sucessor(estado:str)->Set[Tuple[str,str]]:
    """
    Recebe um estado (string) e retorna um conjunto de tuplas (ação,estado atingido)
    para cada ação possível no estado recebido.
    Tanto a ação quanto o estado atingido são strings também.
    :param estado:
    :return:
    """
    sucessores = set()
    pos_vazio = estado.index("_")

    moviments = {
        0: [("direita", 1), ("abaixo", 3)],
        1: [("esquerda", 0), ("direita", 2), ("abaixo", 4)],
        2: [("esquerda", 1), ("abaixo", 5)],
        3: [("acima", 0), ("direita", 4), ("abaixo", 6)],
        4: [("acima", 1), ("esquerda", 3), ("direita", 5), ("abaixo", 7)],
        5: [("acima", 2), ("esquerda", 4), ("abaixo", 8)],
        6: [("acima", 3), ("direita", 7)],
        7: [("acima", 4), ("esquerda", 6), ("direita", 8)],
        8: [("acima", 5), ("esquerda", 7)],
    }
    
    for acao, nova_pos in moviments[pos_vazio]:
        lista_estado = list(estado)
        lista_estado[pos_vazio], lista_estado[nova_pos] = lista_estado[nova_pos], lista_estado[pos_vazio]
        novo_estado = "".join(lista_estado)
        sucessores.add((acao, novo_estado))

    return sucessores


def expande(nodo:Nodo)->Set[Nodo]:
    """
    Recebe um nodo (objeto da classe Nodo) e retorna um conjunto de nodos.
    Cada nodo do conjunto é contém um estado sucessor do nó recebido.
    :param nodo: objeto da classe Nodo
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError


def astar_hamming(estado:str)->list[str]:
    """
    Recebe um estado (string), executa a busca A* com h(n) = soma das distâncias de Hamming e
    retorna uma lista de ações que leva do
    estado recebido até o objetivo ("12345678_").
    Caso não haja solução a partir do estado recebido, retorna None
    :param estado: str
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError


def astar_manhattan(estado:str)->list[str]:
    """
    Recebe um estado (string), executa a busca A* com h(n) = soma das distâncias de Manhattan e
    retorna uma lista de ações que leva do
    estado recebido até o objetivo ("12345678_").
    Caso não haja solução a partir do estado recebido, retorna None
    :param estado: str
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError

#opcional,extra
def bfs(estado:str)->list[str]:
    """
    Recebe um estado (string), executa a busca em LARGURA e
    retorna uma lista de ações que leva do
    estado recebido até o objetivo ("12345678_").
    Caso não haja solução a partir do estado recebido, retorna None
    :param estado: str
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError

#opcional,extra
def dfs(estado:str)->list[str]:
    """
    Recebe um estado (string), executa a busca em PROFUNDIDADE e
    retorna uma lista de ações que leva do
    estado recebido até o objetivo ("12345678_").
    Caso não haja solução a partir do estado recebido, retorna None
    :param estado: str
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError

#opcional,extra
def astar_new_heuristic(estado:str)->list[str]:
    """
    Recebe um estado (string), executa a busca A* com h(n) = sua nova heurística e
    retorna uma lista de ações que leva do
    estado recebido até o objetivo ("12345678_").
    Caso não haja solução a partir do estado recebido, retorna None
    :param estado: str
    :return:
    """
    # substituir a linha abaixo pelo seu codigo
    raise NotImplementedError
