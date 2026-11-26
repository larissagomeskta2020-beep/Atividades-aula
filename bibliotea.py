class Livro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return True
        return False

    def devolver(self):
        
        self.disponivel = True

    def descricao(self):
        status = "Disponivel" if self.disponivel else "Emprestado"
        return f"[{self.isbn}] '{self.titulo}' - {self.autor} ({status})"


class Usuario:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.livros_emprestados = []
        self.limite = 1

    def pegar_livro(self, livro):
        if not livro.disponivel:
            print(f"[ERRO] O livro '{livro.titulo}' nao esta disponivel.")
            return False

        if len(self.livros_emprestados) >= self.limite:
            print(f"[ERRO] {self.nome} atingiu o limite de {self.limite} livro(s).")
            return False

        if livro.emprestar():
            self.livros_emprestados.append(livro)
            print(f"[OK] '{livro.titulo}' emprestado para {self.nome}.")
            return True
        return False

    def devolver_livro(self, livro):
        if livro in self.livros_emprestados:
            livro.devolver()
            self.livros_emprestados.remove(livro)
            print(f"[DEVOLUCAO] '{livro.titulo}' devolvido por {self.nome}.")
        else:
            print(f"[AVISO] {self.nome} nao possui o livro '{livro.titulo}'.")


class Aluno(Usuario):
    def __init__(self, nome, matricula, curso):
        super().__init__(nome, matricula)
        self.curso = curso
        self.limite = 2

    def pegar_livro(self, livro):
        if len(self.livros_emprestados) >= self.limite:
            print(f"[ERRO Aluno - {self.curso}] {self.nome} ja atingiu o limite de {self.limite} livros.")
            return False
        return super().pegar_livro(livro)


class Professor(Usuario):
    def __init__(self, nome, matricula, departamento):
        super().__init__(nome, matricula)
        self.departamento = departamento
        self.limite = 5

    def pegar_livro(self, livro):
        if len(self.livros_emprestados) >= self.limite:
            print(f"[ERRO Professor - {self.departamento}] {self.nome} ja atingiu o limite de {self.limite} livros.")
            return False
        return super().pegar_livro(livro)


if __name__ == "__main__":
    l1 = Livro("Clean Code", "Robert C. Martin", "978-0132350884")
    l2 = Livro("Python Fluente", "Luciano Ramalho", "978-8575224625")
    l3 = Livro("Algoritmos", "Thomas H. Cormen", "978-8535236996")
    l4 = Livro("Arquitetura Limpa", "Robert C. Martin", "978-8550804606")

    aluno = Aluno("Mariana Silva", "2026001", "Ciencia da Computacao")
    prof = Professor("Dr. Carlos Mendes", "PROF-99", "Sistemas de Informacao")

    print("--- Status Inicial ---")
    for livro in [l1, l2, l3, l4]:
        print(livro.descricao())

    print("\n--- Emprestimos Aluno ---")
    aluno.pegar_livro(l1)
    aluno.pegar_livro(l2)
    aluno.pegar_livro(l3)

    print("\n--- Emprestimos Professor ---")
    prof.pegar_livro(l1)
    prof.pegar_livro(l3)
    prof.pegar_livro(l4)

    print("\n--- Devolucao ---")
    aluno.devolver_livro(l1)
    prof.pegar_livro(l1)

    print("\n--- Status Final ---")
    for livro in [l1, l2, l3, l4]:
        print(livro.descricao())