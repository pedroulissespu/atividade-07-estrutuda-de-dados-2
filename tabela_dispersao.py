class NodoEncadeado:
    """Nó de uma lista encadeada para tratamento de colisões."""

    def __init__(self, chave):
        self.chave = chave
        self.prox = None


class TabelaDispersaoEncadeamento:
    """Tabela de dispersão com tratamento de colisões por encadeamento exterior."""

    def __init__(self, m):
        self.m = m
        self.tabela = [None] * m

    # ===================== FUNÇÃO HASH =====================

    def _hash(self, chave):
        """Função hash: h(k) = k mod m."""
        return chave % self.m

    # ===================== INSERÇÃO =====================

    def inserir(self, chave):
        """Insere uma chave na tabela usando encadeamento exterior."""
        indice = self._hash(chave)
        novo = NodoEncadeado(chave)
        novo.prox = self.tabela[indice]
        self.tabela[indice] = novo

    # ===================== BUSCA =====================

    def buscar(self, chave):
        """Busca uma chave na tabela. Retorna True se encontrada."""
        indice = self._hash(chave)
        atual = self.tabela[indice]
        while atual is not None:
            if atual.chave == chave:
                return True
            atual = atual.prox
        return False

    # ===================== REMOÇÃO =====================

    def remover(self, chave):
        """Remove uma chave da tabela. Retorna True se removida."""
        indice = self._hash(chave)
        atual = self.tabela[indice]
        anterior = None

        while atual is not None:
            if atual.chave == chave:
                if anterior is None:
                    self.tabela[indice] = atual.prox
                else:
                    anterior.prox = atual.prox
                return True
            anterior = atual
            atual = atual.prox
        return False

    # ===================== IMPRESSÃO =====================

    def exibir(self):
        """Exibe a tabela de dispersão."""
        resultado = ""
        for i in range(self.m):
            resultado += f"  [{i}]: "
            atual = self.tabela[i]
            elementos = []
            while atual is not None:
                elementos.append(str(atual.chave))
                atual = atual.prox
            resultado += " -> ".join(elementos) if elementos else "∅"
            resultado += "\n"
        return resultado


class TabelaDispersaoEndAberto:
    """Tabela de dispersão com tratamento de colisões por endereçamento aberto."""

    VAZIO = None
    REMOVIDO = "REMOVIDO"

    def __init__(self, m):
        self.m = m
        self.tabela = [self.VAZIO] * m

    # ===================== FUNÇÕES HASH =====================

    def _hash_auxiliar(self, chave):
        """Função hash auxiliar: h'(k) = k."""
        return chave

    def _hash_linear(self, chave, i):
        """Tentativa linear: h(k, i) = (h'(k) + i) mod m."""
        return (self._hash_auxiliar(chave) + i) % self.m

    def _hash_quadratica(self, chave, i, c1=1, c2=3):
        """Tentativa quadrática: h(k, i) = (h'(k) + c1*i + c2*i²) mod m."""
        return (self._hash_auxiliar(chave) + c1 * i + c2 * i * i) % self.m

    def _hash_dupla(self, chave, i):
        """Dispersão dupla: h(k, i) = (h1(k) + i * h2(k)) mod m.
        h1(k) = k, h2(k) = 1 + (k mod (m - 1))."""
        h1 = chave
        h2 = 1 + (chave % (self.m - 1))
        return (h1 + i * h2) % self.m

    # ===================== INSERÇÃO =====================

    def inserir(self, chave, metodo="linear", c1=1, c2=3):
        """Insere uma chave na tabela usando o método especificado."""
        for i in range(self.m):
            if metodo == "linear":
                indice = self._hash_linear(chave, i)
            elif metodo == "quadratica":
                indice = self._hash_quadratica(chave, i, c1, c2)
            elif metodo == "dupla":
                indice = self._hash_dupla(chave, i)
            else:
                raise ValueError(f"Método desconhecido: {metodo}")

            if self.tabela[indice] is self.VAZIO or self.tabela[indice] is self.REMOVIDO:
                self.tabela[indice] = chave
                return indice
        raise OverflowError("Tabela cheia")

    # ===================== BUSCA =====================

    def buscar(self, chave, metodo="linear", c1=1, c2=3):
        """Busca uma chave na tabela. Retorna o índice ou None."""
        for i in range(self.m):
            if metodo == "linear":
                indice = self._hash_linear(chave, i)
            elif metodo == "quadratica":
                indice = self._hash_quadratica(chave, i, c1, c2)
            elif metodo == "dupla":
                indice = self._hash_dupla(chave, i)
            else:
                raise ValueError(f"Método desconhecido: {metodo}")

            if self.tabela[indice] is self.VAZIO:
                return None
            if self.tabela[indice] == chave:
                return indice
        return None

    # ===================== REMOÇÃO =====================

    def remover(self, chave, metodo="linear", c1=1, c2=3):
        """Remove uma chave da tabela (lazy deletion). Retorna True se removida."""
        indice = self.buscar(chave, metodo, c1, c2)
        if indice is not None:
            self.tabela[indice] = self.REMOVIDO
            return True
        return False

    # ===================== IMPRESSÃO =====================

    def exibir(self):
        """Exibe a tabela de dispersão."""
        resultado = ""
        for i in range(self.m):
            valor = self.tabela[i]
            if valor is self.VAZIO:
                resultado += f"  [{i:>2}]: ∅\n"
            elif valor is self.REMOVIDO:
                resultado += f"  [{i:>2}]: REMOVIDO\n"
            else:
                resultado += f"  [{i:>2}]: {valor}\n"
        return resultado

    def limpar(self):
        """Limpa a tabela."""
        self.tabela = [self.VAZIO] * self.m


def _imprimir_tabela_enc(tabela, rotulo=""):
    """Função auxiliar para imprimir tabela com encadeamento."""
    if rotulo:
        print(f"\n{rotulo}")
    print(tabela.exibir(), end="")


def _imprimir_tabela_ea(tabela, rotulo=""):
    """Função auxiliar para imprimir tabela com endereçamento aberto."""
    if rotulo:
        print(f"\n{rotulo}")
    print(tabela.exibir(), end="")


def exercicio_1():
    """
    Questão 1: Tabela de dispersão com encadeamento exterior.
    Chaves: (5, 28, 19, 15, 20, 33, 12, 17, 10).
    Tabela de tamanho m = 9, h(k) = k mod 9.
    """
    print("=" * 70)
    print("QUESTÃO 1 - Tabela de Dispersão (Encadeamento Exterior)")
    print("=" * 70)

    m = 9
    tabela = TabelaDispersaoEncadeamento(m)
    chaves = [5, 28, 19, 15, 20, 33, 12, 17, 10]

    print(f"\nTabela de tamanho m = {m}")
    print(f"Função hash: h(k) = k mod {m}")
    print(f"Chaves: {chaves}")

    # --- Inserção passo a passo ---
    print("\n" + "-" * 70)
    print("  INSERÇÃO PASSO A PASSO")
    print("-" * 70)

    for i, chave in enumerate(chaves):
        indice = tabela._hash(chave)
        tabela.inserir(chave)
        _imprimir_tabela_enc(tabela, f"Passo {i + 1}: Inserindo {chave} -> h({chave}) = {chave} mod {m} = {indice}")

    # --- Busca ---
    print("\n" + "-" * 70)
    print("  BUSCA")
    print("-" * 70)

    for chave in [19, 33, 99]:
        encontrada = tabela.buscar(chave)
        status = "ENCONTRADA" if encontrada else "NÃO ENCONTRADA"
        print(f"\n  Buscar {chave}: {status}")

    # --- Remoção ---
    print("\n" + "-" * 70)
    print("  REMOÇÃO")
    print("-" * 70)

    for chave in [19, 20]:
        removida = tabela.remover(chave)
        status = "REMOVIDA" if removida else "NÃO ENCONTRADA"
        _imprimir_tabela_enc(tabela, f"Removendo {chave}: {status}")


def exercicio_2():
    """
    Questão 2: Tabela de dispersão com endereçamento aberto.
    Chaves: (10, 22, 31, 4, 15, 28, 17, 88, 59).
    Tabela de comprimento m = 11, h'(k) = k.
    Tentativa linear, quadrática (c1=1, c2=3) e dispersão dupla.
    """
    print("\n" + "=" * 70)
    print("QUESTÃO 2 - Tabela de Dispersão (Endereçamento Aberto)")
    print("=" * 70)

    m = 11
    chaves = [10, 22, 31, 4, 15, 28, 17, 88, 59]

    print(f"\nTabela de comprimento m = {m}")
    print(f"Função hash auxiliar: h'(k) = k")
    print(f"Chaves: {chaves}")

    # --- Tentativa Linear ---
    print("\n" + "-" * 70)
    print("  TENTATIVA LINEAR: h(k, i) = (h'(k) + i) mod m")
    print("-" * 70)

    tabela = TabelaDispersaoEndAberto(m)

    for i, chave in enumerate(chaves):
        pos = tabela.inserir(chave, metodo="linear")
        hash_base = chave % m
        colisoes = (pos - hash_base) % m
        info = f"h'({chave}) = {hash_base}"
        if colisoes > 0:
            info += f", {colisoes} colisão(ões), posição final = {pos}"
        else:
            info += f", posição = {pos}"
        _imprimir_tabela_ea(tabela, f"Passo {i + 1}: Inserindo {chave} -> {info}")

    # --- Busca e remoção (linear) ---
    print("\n  Busca e Remoção (Tentativa Linear):")
    for chave in [22, 59]:
        idx = tabela.buscar(chave, metodo="linear")
        print(f"  Buscar {chave}: posição {idx}")
    tabela.remover(22, metodo="linear")
    _imprimir_tabela_ea(tabela, "  Após remover 22:")

    # --- Tentativa Quadrática ---
    print("\n" + "-" * 70)
    print("  TENTATIVA QUADRÁTICA: h(k, i) = (h'(k) + 1·i + 3·i²) mod m")
    print("-" * 70)

    tabela = TabelaDispersaoEndAberto(m)

    for i, chave in enumerate(chaves):
        pos = tabela.inserir(chave, metodo="quadratica", c1=1, c2=3)
        hash_base = chave % m
        info = f"h'({chave}) = {hash_base}"
        if pos != hash_base:
            info += f", colisão, posição final = {pos}"
        else:
            info += f", posição = {pos}"
        _imprimir_tabela_ea(tabela, f"Passo {i + 1}: Inserindo {chave} -> {info}")

    # --- Busca e remoção (quadrática) ---
    print("\n  Busca e Remoção (Tentativa Quadrática):")
    for chave in [22, 59]:
        idx = tabela.buscar(chave, metodo="quadratica", c1=1, c2=3)
        print(f"  Buscar {chave}: posição {idx}")
    tabela.remover(22, metodo="quadratica", c1=1, c2=3)
    _imprimir_tabela_ea(tabela, "  Após remover 22:")

    # --- Dispersão Dupla ---
    print("\n" + "-" * 70)
    print("  DISPERSÃO DUPLA: h(k, i) = (h1(k) + i·h2(k)) mod m")
    print("  h1(k) = k, h2(k) = 1 + (k mod (m - 1))")
    print("-" * 70)

    tabela = TabelaDispersaoEndAberto(m)

    for i, chave in enumerate(chaves):
        pos = tabela.inserir(chave, metodo="dupla")
        h1 = chave
        h2 = 1 + (chave % (m - 1))
        hash_base = chave % m
        info = f"h1({chave}) = {hash_base}, h2({chave}) = {h2}"
        if pos != hash_base:
            info += f", colisão, posição final = {pos}"
        else:
            info += f", posição = {pos}"
        _imprimir_tabela_ea(tabela, f"Passo {i + 1}: Inserindo {chave} -> {info}")

    # --- Busca e remoção (dupla) ---
    print("\n  Busca e Remoção (Dispersão Dupla):")
    for chave in [22, 59]:
        idx = tabela.buscar(chave, metodo="dupla")
        print(f"  Buscar {chave}: posição {idx}")
    tabela.remover(22, metodo="dupla")
    _imprimir_tabela_ea(tabela, "  Após remover 22:")


if __name__ == "__main__":
    exercicio_1()
    exercicio_2()
