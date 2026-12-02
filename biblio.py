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


def cadastrar_usuario():
    """Cadastra um novo usuário."""
    print("\n--- CADASTRO DE USUÁRIO ---")

    codigo = ler_texto_obrigatorio("Código do usuário: ")
    if codigo == "":
        print("Erro: o código do usuário não pode ficar vazio.")
        return
    # Código deve ser único
    if buscar_usuario(codigo) is not None:
        print(
            f"Erro: já existe um usuário cadastrado com o código '{codigo}'."
        )
        return

    nome = ler_texto_obrigatorio("Nome completo: ")
    if nome == "":
        print("Erro: o nome deve ser informado.")
        return

    # Tipo deve estar entre as opções permitidas
    tipo = normalizar_tipo(
        input("Tipo de usuário (estudante / professor / funcionário): ")
    )
    if tipo not in TIPOS_USUARIO:
        print(
            "Erro: tipo inválido. Escolha entre estudante, professor ou funcionário."
        )
        return

    setor = ler_texto_obrigatorio("Curso ou setor: ")
    if setor == "":
        print("Erro: o curso ou setor deve ser informado.")
        return

    # Cada usuário tem seus próprios contadores de empréstimos
    usuario = {
        "codigo": codigo,
        "nome": nome,
        "tipo": tipo,
        "setor": setor,
        "emprestimos_realizados": 0,
        "emprestimos_ativos": 0,
    }
    usuarios.append(usuario)
    print(f"Usuário '{nome}' cadastrado com sucesso!")


# ---------- Listagens ----------
def listar_livros():
    """Exibe todos os livros cadastrados."""
    print("\n--- LISTA DE LIVROS ---")
    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return

    print(
        f"{'Código':<10}{'Título':<30}{'Autor':<22}{'Categoria':<16}"
        f"{'Total':>6}{'Disp.':>7}"
    )
    print("-" * 91)
    for livro in livros:
        print(
            f"{livro['codigo'][:9]:<10}{livro['titulo'][:28]:<30}"
            f"{livro['autor'][:20]:<22}{livro['categoria'][:14]:<16}"
            f"{livro['total']:>6}{livro['disponiveis']:>7}"
        )


def listar_usuarios():
    """Exibe todos os usuários cadastrados."""
    print("\n--- LISTA DE USUÁRIOS ---")
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return

    print(f"{'Código':<10}{'Nome':<30}{'Tipo':<14}{'Curso/Setor':<25}")
    print("-" * 79)
    for usuario in usuarios:
        print(
            f"{usuario['codigo'][:9]:<10}{usuario['nome'][:28]:<30}"
            f"{usuario['tipo']:<14}{usuario['setor'][:24]:<25}"
        )


# ---------- Empréstimo e devolução ----------
def realizar_emprestimo():
    """Registra o empréstimo de um livro."""
    print("\n--- REALIZAR EMPRÉSTIMO ---")

    codigo_usuario = ler_texto_obrigatorio("Código do usuário: ")
    usuario = buscar_usuario(codigo_usuario)
    if usuario is None:
        print("Erro: usuário não encontrado.")
        return

    codigo_livro = ler_texto_obrigatorio("Código do livro: ")
    livro = buscar_livro(codigo_livro)
    if livro is None:
        print("Erro: livro não encontrado.")
        return

    # Precisa haver ao menos um exemplar disponível
    if livro["disponiveis"] < 1:
        print("Erro: não há exemplares disponíveis deste livro no momento.")
        return

    dias = ler_inteiro_positivo("Quantidade de dias de empréstimo: ")
    if dias is None:
        print(
            "Erro: a quantidade de dias deve ser um número inteiro positivo."
        )
        return

    # Atualiza estoque do livro e contadores do usuário
    livro["disponiveis"] -= 1
    usuario["emprestimos_realizados"] += 1
    usuario["emprestimos_ativos"] += 1

    # Registra o empréstimo apenas com os dias previstos
    emprestimos.append(
        {
            "usuario": usuario["codigo"],
            "livro": livro["codigo"],
            "dias": dias,
            "ativo": True,
        }
    )
    print(
        f"Empréstimo registrado: '{livro['titulo']}' para {usuario['nome']} "
        f"por {dias} dia(s)."
    )


def realizar_devolucao():
    """Registra a devolução de um livro."""
    print("\n--- REALIZAR DEVOLUÇÃO ---")

    codigo_usuario = ler_texto_obrigatorio("Código do usuário: ")
    codigo_livro = ler_texto_obrigatorio("Código do livro: ")

    # Verifica se existe empréstimo ativo correspondente
    emprestimo = buscar_emprestimo_ativo(codigo_usuario, codigo_livro)
    if emprestimo is None:
        print(
            "Erro: não existe empréstimo ativo deste livro para este usuário."
        )
        return

    # Encerra o empréstimo e atualiza livro e usuário
    emprestimo["ativo"] = False
    livro = buscar_livro(emprestimo["livro"])
    livro["disponiveis"] += 1
    usuario = buscar_usuario(emprestimo["usuario"])
    usuario["emprestimos_ativos"] -= 1

    print(
        f"Devolução registrada: '{livro['titulo']}' devolvido por {usuario['nome']}."
    )


# ---------- Consultas ----------
def consultar_livro():
    """Exibe a situação de um livro pelo código."""
    print("\n--- SITUAÇÃO DO LIVRO ---")
    codigo = ler_texto_obrigatorio("Código do livro: ")
    livro = buscar_livro(codigo)

    if livro is None:
        print(f"Erro: não existe livro cadastrado com o código '{codigo}'.")
        return

    emprestados = livro["total"] - livro["disponiveis"]
    print(f"Código.................: {livro['codigo']}")
    print(f"Título.................: {livro['titulo']}")
    print(f"Autor..................: {livro['autor']}")
    print(f"Categoria..............: {livro['categoria']}")
    print(f"Total de exemplares....: {livro['total']}")
    print(f"Exemplares disponíveis.: {livro['disponiveis']}")
    print(f"Exemplares emprestados.: {emprestados}")


def resumo_biblioteca():
    """Gera os indicadores gerais da biblioteca."""
    print("\n--- RESUMO DA BIBLIOTECA ---")

    total_livros = len(livros)
    total_usuarios = len(usuarios)

    # Conta empréstimos que ainda não foram devolvidos
    emprestimos_ativos = 0
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            emprestimos_ativos += 1

    # Soma exemplares totais e disponíveis
    total_disponiveis = 0
    total_exemplares = 0
    for livro in livros:
        total_disponiveis += livro["disponiveis"]
        total_exemplares += livro["total"]
    total_emprestados = total_exemplares - total_disponiveis

    print(f"Total de livros cadastrados.......: {total_livros}")
    print(f"Total de usuários cadastrados.....: {total_usuarios}")
    print(f"Total de empréstimos ativos.......: {emprestimos_ativos}")
    print(f"Total de exemplares disponíveis...: {total_disponiveis}")
    print(f"Total de exemplares emprestados...: {total_emprestados}")


# ---------- Programa principal ----------
def main():
    """Mantém o menu ativo até o usuário encerrar."""
    opcao = ""
    while opcao != "0":
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_livro()
            case "2":
                cadastrar_usuario()
            case "3":
                listar_livros()
            case "4":
                listar_usuarios()
            case "5":
                realizar_emprestimo()
            case "6":
                realizar_devolucao()
            case "7":
                consultar_livro()
            case "8":
                resumo_biblioteca()
            case "0":
                print("\nEncerrando o BiblioPy. Até logo!")
            case _:
                print("Opção inválida! Escolha um número entre 0 e 8.")


if __name__ == "__main__":
    main()
