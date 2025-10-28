from datetime import datetime
import time
import shelve

def criar_usuario(nome, senha, saldo=0.0):
    with shelve.open('usuarios_db') as db:
        if nome in db:
            print("Usuário já existe.")
        else:
            db[nome] = {'senha': senha, 'saldo': saldo}
            print(f"Usuário '{nome}' criado com sucesso.")

def mudar_senha(nome, nova_senha):
    with shelve.open('usuarios_db', writeback=True) as db:
        if nome in db:
            db[nome]['senha'] = nova_senha
            print("Senha atualizada com sucesso.")
        else:
            print("Usuário não encontrado.")

def autenticar_usuario(nome, senha):
    with shelve.open('usuarios_db') as db:
        return nome in db and db[nome]['senha'] == senha

def consultar_saldo(nome):
    with shelve.open('usuarios_db') as db:
        if nome in db:
            return db[nome]['saldo']
        else:
            return None

def atualizar_saldo(nome, valor):
    with shelve.open('usuarios_db', writeback=True) as db:
        if nome in db:
            db[nome]['saldo'] += valor
            print(f"Novo saldo: R${db[nome]['saldo']:.2f}")
        else:
            print("Usuário não encontrado.")

def limpar_dados():
    with shelve.open('usuarios_db') as db:
        for chave in list(db.keys()):
            del db[chave]
        print("Todos os dados foram apagados.")

def listar_usuarios():
    with shelve.open('usuarios_db') as db:
        print("Usuários cadastrados:")
        for nome in db:
            print(f"- {nome}")

def menu():
    time.sleep(0.5)
    print("-- MENU DE OPÇÕES --")
    time.sleep(0.2)
    print("1 | Registro de Usuário")
    time.sleep(0.2)
    print("2 | Área do Usuário")
    time.sleep(0.2)
    print("3 | Área do Administrador")
    time.sleep(0.2)
    entrada = input("4 | Sair\n")
    return entrada

def registro():
    while True:
        time.sleep(0.5)
        print("-- MENU DE REGISTRO --")
        time.sleep(0.2)
        print("1 | Registrar")
        time.sleep(0.2)
        print("2 | Mudar Senha")
        time.sleep(0.2)
        entradav2 = input("3 | Voltar\n")

        try:
            entradav2 = int(entradav2)
            if entradav2 == 3:
                return
            elif entradav2 == 1:
                nome = input("Nome de usuário: ")
                senha = input("Senha: ")
                criar_usuario(nome, senha)
            elif entradav2 == 2:
                nome = input("Nome de usuário: ")
                senha = input("Senha atual: ")

                with shelve.open('usuarios_db') as db:
                    if nome not in db:
                        print("Usuário INCORRETO.")
                    elif db[nome]['senha'] != senha:
                        print("Senha INCORRETA.")
                    else:
                        nova_senha = input("Nova senha: ")
                        mudar_senha(nome, nova_senha)
            else:
                print("OPÇÃO INVÁLIDA!")
        except ValueError:
            print("ERRO! ISSO NÃO É UM NÚMERO!")

def usuario():
    nome = input("Usuário: ")
    senha = input("Senha: ")
    if not autenticar_usuario(nome, senha):
        print("Usuário ou senha incorretos.")
        return

    while True:
        time.sleep(0.5)
        print("-- ÁREA DO USUÁRIO --")
        time.sleep(0.2)
        print("1 | Depósito")
        time.sleep(0.2)
        print("2 | Saque")
        time.sleep(0.2)
        print("3 | Pix")
        time.sleep(0.2)
        entradav3 = input("4 | Voltar\n")

        try:
            entradav3 = int(entradav3)
            if entradav3 == 4:
                return
            elif entradav3 == 1:
                valor = float(input("Valor para depósito: R$"))
                atualizar_saldo(nome, valor)
                hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
                with open('Logs.txt', "a") as f:
                    f.write(f"[{hora}] O Usuário:{nome} depositou R${valor}\n")
            elif entradav3 == 2:
                valor = float(input("Valor para saque: R$"))
                saldo = consultar_saldo(nome)
                if saldo is not None and saldo >= valor:
                    atualizar_saldo(nome, -valor)
                    hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
                    with open('Logs.txt', "a") as f:
                        f.write(f"[{hora}] O Usuário:{nome} sacou R${valor}\n")
                else:
                    print("Saldo insuficiente.")

            elif entradav3 == 3:
                destino = input("Usuário destino: ")
                valor = float(input("Valor do Pix: R$"))
                saldo = consultar_saldo(nome)
                if saldo is not None and saldo >= valor:
                    atualizar_saldo(nome, -valor)
                    atualizar_saldo(destino, valor)
                    hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
                    with open('Logs.txt', "a") as f:
                        f.write(f"[{hora}] O Usuário:{nome} tranferiu R${valor} para o Usuário:{destino}\n")
                else:
                    print("Saldo insuficiente ou usuário destino inválido.")

            else:
                print("Opção inválida!")
        except ValueError:
            print("ERRO! Valor inválido!")

def admin():
    tentativas = 0
    verify = False
    while tentativas < 3 and not verify:
        print("-- LOGIN ADMINISTRADOR -- ")
        user = input("Digite seu usuário: ")
        senha = input("Digite sua senha: ")
        if user == "admin" and senha == "admin":
            print("Login BEM-SUCEDIDO!")
            verify = True
        else:
            tentativas += 1
            print(f"Login INCORRETO! [{tentativas}/3]")
    if not verify:
        print("Número MÁXIMO de tentativas atingido.")
        return

    while True:
        time.sleep(0.5)
        print("-- ÁREA DO ADMINISTRADOR --")
        time.sleep(0.2)
        print("1 | Limpeza")
        time.sleep(0.2)
        print("2 | Consulta de Usuários")
        time.sleep(0.2)
        print("3 | Ver Saldo de Usuário")
        time.sleep(0.2)
        entradav3 = input("4 | Voltar\n")

        try:
            entradav3 = int(entradav3)
            if entradav3 == 4:
                return
            elif entradav3 == 1:
                limpar_dados()
            elif entradav3 == 2:
                listar_usuarios()
            elif entradav3 == 3:
                nome = input("Usuário: ")
                saldo = consultar_saldo(nome)
                if saldo is not None:
                    print(f"Saldo de {nome}: R${saldo:.2f}")
                else:
                    print("Usuário não encontrado.")
            else:
                print("Opção inválida!")
        except ValueError:
            print("ERRO! Isso não é um número!")

while True:
    entrada = menu()
    print("---------------------")

    try:
        entrada = int(entrada)
        if entrada == 1:
            registro()
        elif entrada == 2:
            usuario()
        elif entrada == 3:
            admin()
        elif entrada == 4:
            print("-- VOCÊ SAIU DO SISTEMA --")
            break
        else:
            print("Opção INVÁLIDA!")
    except ValueError:
        print("ERRO! Isso não é um número!")