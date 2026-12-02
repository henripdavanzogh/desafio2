"""BiblioPy - Gerenciamento de biblioteca."""

# Dados mantidos em memória
livros = []
usuarios = []
emprestimos = []

TIPOS_USUARIO = ["estudante", "professor", "funcionário"]


# ---------- Funções auxiliares de entrada ----------
def ler_texto_obrigatorio(mensagem):
    """Lê um texto e remove espaços nas pontas."""
    return input(mensagem).strip()


def ler_inteiro_positivo(mensagem):
    """Lê um inteiro maior que zero ou devolve None se inválido."""
    texto = input(mensagem).strip()
    if not texto.lstrip("+").isdigit():
        return None
    valor = int(texto)
    if valor <= 0:
        return None
    return valor


def normalizar_tipo(texto):
    """Padroniza o tipo de usuário digitado."""
    texto = texto.strip().lower()
    if texto == "funcionario":
        texto = "funcionário"
    return texto


# ---------- Menu ----------
def exibir_menu():
    """Apresenta o menu principal."""
    print("========================================")
    print("BIBLIOPY | MENU PRINCIPAL")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuário")
    print("3 - Listar livros")
    print("4 - Listar usuários")
    print("5 - Realizar empréstimo")
    print("6 - Realizar devolução")
    print("7 - Consultar situação de um livro")
    print("8 - Consultar resumo da biblioteca")
    print("0 - Encerrar aplicação")
    print("========================================")

    # ---------- Buscas ----------


def buscar_livro(codigo):
    """Localiza um livro pelo código."""
    for livro in livros:
        if livro["codigo"].lower() == codigo.lower():
            return livro
    return None


def buscar_usuario(codigo):
    """Localiza um usuário pelo código."""
    for usuario in usuarios:
        if usuario["codigo"].lower() == codigo.lower():
            return usuario
    return None


def buscar_emprestimo_ativo(codigo_usuario, codigo_livro):
    """Localiza um empréstimo ativo de um usuário para um livro."""
    for emprestimo in emprestimos:
        if (
            emprestimo["ativo"]
            and emprestimo["usuario"].lower() == codigo_usuario.lower()
            and emprestimo["livro"].lower() == codigo_livro.lower()
        ):
            return emprestimo
    return None


# ---------- Cadastros ----------
def cadastrar_livro():
    """Cadastra um novo livro."""
    print("\n--- CADASTRO DE LIVRO ---")

    codigo = ler_texto_obrigatorio("Código do livro: ")
    if codigo == "":
        print("Erro: o código do livro não pode ficar vazio.")
        return
    # Código deve ser único
    if buscar_livro(codigo) is not None:
        print(f"Erro: já existe um livro cadastrado com o código '{codigo}'.")
        return

    titulo = ler_texto_obrigatorio("Título da obra: ")
    if titulo == "":
        print("Erro: o título não pode estar vazio.")
        return

    autor = ler_texto_obrigatorio("Nome do autor: ")
    if autor == "":
        print("Erro: o nome do autor deve ser informado.")
        return

    categoria = ler_texto_obrigatorio("Categoria da obra: ")
    if categoria == "":
        print("Erro: a categoria deve ser informada.")
        return

    quantidade = ler_inteiro_positivo("Quantidade total de exemplares: ")
    if quantidade is None:
        print("Erro: a quantidade deve ser um número inteiro maior que zero.")
        return

    # Disponíveis começa igual ao total
    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "total": quantidade,
        "disponiveis": quantidade,
    }
    livros.append(livro)
    print(f"Livro '{titulo}' cadastrado com sucesso!")
