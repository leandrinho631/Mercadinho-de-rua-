from services.client import list_client, inserir_usuario, atualizar_dados, meus_dados, excluir_perfil, excluir_clientee
from services.employess import inserir_employees,listar_funcionarios, excluir_funcionario
from services.produtos import registrar_produtos, listar_produtos, excluir_produto
from services.fornecedor import listar_fornecedor, cadastrar_fornecedor, relacionar_fornecedor_produto
from services.vendas import realizar_compra, listar_vendas
from services.carrinho import adicionar_carrinho, visualizar_carrinho, remover_carrinho, finalizar_compra


import pwinput
def submenu_cliente():
    while True:
        print("1 - Exibir todos os clientes")
        print("2 - Cadastrar novo cliente")
        print("3 - Excluir cliente")
        print("4 - Sair")
        opcao = int(input("Opção: "))

        if opcao == 1:
            list_client()
            input("\nPressione ENTER para continuar...")

        elif opcao == 2:
            nome = input("Digite seu nome: ")
            telefone = input("Digite seu telefone: ")
            email = input("Digite seu email: ")
            password = pwinput.pwinput("Digite sua senha: ")
            inserir_usuario(nome, telefone, email, password)
            
            input("\nPressione ENTER para continuar...")

        elif opcao == 3:
            excluir_clientee()
            input("\nPressione ENTER para continuar...")

        elif opcao == 4:
            break

        else:
            print("Digite apenas números")



def submenu_funcionario():
     while True:
        print("1 - Exibir todos os Funcionários")
        print("2 - Cadastrar novo Funcionário")
        print("3 - Excluir Funcionário")
        print("4 - Sair ")
        opcao = int(input("Opção: "))

        if opcao == 1:
            listar_funcionarios()
            input("\nPressione ENTER para continuar...")

        elif opcao == 2:
            nome = input("Digite seu nome: ")
            cargo = input("Cargo em que atua na empresa: ")
            cpf = input("CPF: ")
            email = input("Digite seu email: ")
            senha = pwinput.pwinput("Digite sua senha: ")
            inserir_employees(nome, cargo, cpf, email, senha)

            input("\nPressione ENTER para continuar...")

        elif opcao == 3:
            excluir_funcionario()
            input("\nPressione ENTER para continuar...")

        elif opcao == 4:
            break
        else:
            print("Digite apenas números")


def submenu_fornecedor():
    while True:
        print("1 - Exibir todos os Fornecedores")
        print("2 - Cadastrar novo Fornecedor")
        print("3 - Fornecedor e Produtos")
        print("4 - Sair")
        opcao = int(input("Opção: "))

        if opcao == 1:
            listar_fornecedor()
            input("\nPressione ENTER para continuar...")

        elif opcao == 2:
            nome = input("Nome do fornecedor: ")
            telefone = int(input("Digite seu número de telefone: "))
            cnpj = input("Digite seu CNPJ: ")
            cadastrar_fornecedor(nome, telefone, cnpj)
            
            input("\nPressione ENTER para continuar...")

        elif opcao == 3:
            relacionar_fornecedor_produto()
            input("\nPressione ENTER para continuar...")
        elif opcao == 4:
            break
        else:
            print("Digite apenas números")


def submenu_produto():
    while True:
        print("1 - Exibir todos os Produtos")
        print("2 - Registrar novo Produto")
        print("3 - Excluir Produto")
        print("4 - Sair")

        opcao = int(input("Opção: "))

        if opcao == 1:
            listar_produtos()
            input("\nPressione ENTER para continuar...")
        elif opcao == 2:
            registrar_produtos()
            input("\nPressione ENTER para continuar...")
        elif opcao == 3:   
             excluir_produto()
        elif opcao == 4:
            break
        else:
            print("Digite apenas números")





def submenu(email):
    while True: 



        print("╔══════════════════════════════════════╗")
        print("║           MENU DO CLIENTE            ║")
        print("╠══════════════════════════════════════╣")
        print("║ 1 - Listar produtos                  ║")
        print("║ 2 - Realizar compra                  ║")
        print("║ 3 - Meu carrinho                     ║")
        print("║ 4 - Meus dados                       ║")
        print("║ 5 - Atualizar dados                  ║")
        print("║ 6 - Sair                             ║")
        print("║                                      ║")
        print("╚══════════════════════════════════════╝")

        sub_opcao = int(input("Opção: "))

        if sub_opcao == 1:
            listar_produtos()
            input("\nPressione ENTER para continuar...")

            
        elif sub_opcao == 2:
            realizar_compra(email)
            input("\nPressione ENTER para continuar...")
        elif sub_opcao == 3:
            submenu_carrinho(email)

        elif sub_opcao == 4:
            meus_dados(email)
            input("\nPressione ENTER para continuar...")

        elif sub_opcao == 5:
            email = atualizar_dados(email)
        
        
        elif sub_opcao == 6:
                break
    
        else:
            print("Digite uma opção válida.")


def panel_admin(email_admin: str):

    while True:
        print("\n" + "=" * 40)
        print("          PAINEL ADMINISTRATIVO")
        print("=" * 40)
        print("""
        [1]  👥 Clientes
        [2]  👨‍💼 Funcionários
        [3]  🏭 Fornecedores
        [4]  📦 Produtos
        [5]  🛒 Vendas
        [6]  🚪 Sair
        """)

        print("=" * 40)
        opcao = int(input("  Escolha uma opção: "))
        print("=" * 40)

        if opcao == 1:
           submenu_cliente()

        elif opcao == 2:
            submenu_funcionario()

        elif opcao == 3:
            submenu_fornecedor()

        elif opcao == 4:
            submenu_produto()
            
        elif opcao == 5:
            listar_vendas()
            input("\nPressione ENTER para continuar...")

        elif opcao == 6:
           break
            
        else:
            print("Digite apenas numeros")



def submenu_carrinho(email):

    while True:
        print("\n╔══════════════════════════════════════════╗")
        print("║              MEU CARRINHO                 ║")
        print("╠══════════════════════════════════════════╣")
        print("║  1 - Adicionar produto ao carrinho        ║")
        print("║  2 - Visualizar meu carrinho              ║")
        print("║  3 - Remover produto do carrinho          ║")
        print("║  4 - Finalizar compra                     ║")
        print("║  5 - Voltar                               ║")
        print("╚══════════════════════════════════════════╝")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_carrinho(email)
            input("\nPressione ENTER para continuar...")

        elif opcao == "2":
            visualizar_carrinho(email)
            input("\nPressione ENTER para continuar...")

        elif opcao == "3":
            remover_carrinho(email)
            input("\nPressione ENTER para continuar...")

        elif opcao == "4":
            finalizar_compra(email)
            input("\nPressione ENTER para continuar...")

        elif opcao == "5":
            break

        else:
            print("Opção inválida! Tente novamente.")