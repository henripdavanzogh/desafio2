"""BiblioPy - Gerenciamento de biblioteca em modo texto (requer Python 3.10+)."""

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