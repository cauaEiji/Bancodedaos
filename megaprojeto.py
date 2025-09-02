import sqlite3

# Conectar ao banco (ou criar se não existir)
conexao = sqlite3.connect("Banco.db")
cursor = conexao.cursor()

# Criar a tabela usuários (CPF como TEXT para preservar zeros à esquerda)
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    cpf TEXT PRIMARY KEY,
    nome TEXT
)
""")
conexao.commit()

# Função para padronizar CPF (remover pontos, hífen e espaços)
def padronizar_cpf(cpf):
    return cpf.replace(".", "").replace("-", "").strip()

# Função para verificar se o CPF já existe
def cpf_existe(cpf):
    cpf = padronizar_cpf(cpf)
    cursor.execute("SELECT * FROM usuarios WHERE cpf = ?", (cpf,))
    return cursor.fetchone() is not None

# Função para adicionar um usuário
def adicionar_usuario(cpf, nome):
    cpf = padronizar_cpf(cpf)
    if cpf_existe(cpf):
        print(f"Erro: CPF {cpf} já cadastrado. Não é possível adicionar novamente.")
        return
    cursor.execute("INSERT INTO usuarios (cpf, nome) VALUES (?, ?)", (cpf, nome))
    conexao.commit()
    print(f"Usuário {nome} adicionado com sucesso!")

# Função para listar todos os usuários
def listar_usuarios():
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    if usuarios:
        print("\nLista de usuários:")
        for u in usuarios:
            print(f"CPF: {u[0]} | Nome: {u[1]}")
    else:
        print("Nenhum usuário cadastrado.")

# Função para buscar usuário por CPF
def buscar_usuario(cpf):
    cpf = padronizar_cpf(cpf)
    cursor.execute("SELECT * FROM usuarios WHERE cpf = ?", (cpf,))
    usuario = cursor.fetchone()
    if usuario:
        print(f"Usuário encontrado: CPF: {usuario[0]} | Nome: {usuario[1]}")
    else:
        print("Usuário não encontrado.")

# Função para remover usuário pelo CPF (somente master)
def remover_usuario(cpf):
    master_senha = "1234"  # exemplo de senha de master
    senha = input("Digite a senha de master para remover usuário: ")
    
    if senha != master_senha:
        print("Senha incorreta. Acesso negado.")
        return
    
    cpf = padronizar_cpf(cpf)
    cursor.execute("SELECT * FROM usuarios WHERE cpf = ?", (cpf,))
    usuario = cursor.fetchone()
    
    if usuario:
        cursor.execute("DELETE FROM usuarios WHERE cpf = ?", (cpf,))
        conexao.commit()
        print(f"Usuário {usuario[1]} removido com sucesso!")
    else:
        print("Usuário não encontrado.")

# Menu simples
while True:
    print("\n=== MENU ===")
    print("1 - Adicionar usuário")
    print("2 - Listar usuários")
    print("3 - Buscar usuário por CPF")
    print("4 - Sair")
    print("5 - Remover usuário por CPF (master)")
    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        cpf = input("Digite o CPF (apenas números ou com pontos/hífen): ")
        nome = input("Digite o nome: ")
        adicionar_usuario(cpf, nome)
    elif escolha == "2":
        listar_usuarios()
    elif escolha == "3":
        cpf = input("Digite o CPF para buscar: ")
        buscar_usuario(cpf)
    elif escolha == "4":
        print("Saindo...")
        break
    elif escolha == "5":
        cpf = input("Digite o CPF do usuário a ser removido: ")
        remover_usuario(cpf)
    else:
        print("❌ Opção inválida. Tente novamente.")

# Fechar a conexão
conexao.close()
