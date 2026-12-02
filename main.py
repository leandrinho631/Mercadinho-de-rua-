
from services.client import inserir_usuario, login
from submenus import panel_admin, submenu
import pwinput



while True:
    print("=======================================")
    print("========== Mercadinho de Rua ==========")
    print("=======================================")
    print(" 1 - Criar usuário \n 2 - Entrar \n 3 - Entrar como ADM \n 4 - Sair")
    opcao = int(input("Opção: "))
    if opcao == 1:
            nome = input("Digite seu nome: ")
            telefone = input("Digite seu telefone: ")
            email = input("Digite seu email: ")
            password = pwinput.pwinput("Digite sua senha: ")
            inserir_usuario(nome, telefone, email, password)
    elif opcao == 2:
    
        email = input("Digite seu email: ")
        password = pwinput.pwinput("Digite sua senha: ")
        clinte_logged = login(email, password)
        if clinte_logged:
            print(clinte_logged)
            submenu(email)
            
        else:
            print("Email ou senha inválidos")
        
        

    elif opcao == 3:
        email_admin = input("Digite email de administrador: ")
        senha_admin = pwinput.pwinput("Digite a senha: ")

        if email_admin == "adm" and senha_admin == "adm":
            print("Login de administrador realizado com sucesso!")
            
            panel_admin(email_admin)
            
        else:
            print("Email ou senha de administrador inválidos!")



    else:
        
        break


