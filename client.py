from config.conect import criar_conexao
from config.cypt import checar_password, criptografar
import pwinput

def inserir_usuario(nome: str, telefone: str, email: str, password: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()
        password = criptografar(password)
        sql = "INSERT INTO cliente(nome, telefone, email, password) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nome, telefone, email, password))
        con.commit()
        
        print("Cliente cadastrado com sucesso!")

    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()


def login(email: str, password: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()


        sql = "SELECT * FROM cliente WHERE email=%s"
        cursor.execute(sql, (email,))
        user = cursor.fetchone()
        if user and checar_password(password, bytes(user[4])):
            return user
        return None

    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()

def list_client():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT * FROM cliente"
        cursor.execute(sql)

        clientes = cursor.fetchall()
        
        for cliente in clientes:
            print(f"ID: {cliente[0]} | Nome: {cliente[1]} | E-mail: {cliente[3]}")

    except Exception as e:
        print(e)
    finally:
        con.close()
        cursor.close()




            




def excluir_perfil(email: str, password: str):
    con = criar_conexao()
    cursor = con.cursor()

    try:
        sql = "DELETE FROM cliente WHERE email=%s and password=%s RETURNING email"
        cursor.execute(sql, (email, password))
        user = cursor.fetchone()

        if user is None:
            print("Email ou senha incorretos!")
            return

        con.commit()
        print("Perfil excluído com sucesso!")

    except Exception as e:
        print(e)
    finally:
        con.close()
        cursor.close()


def meus_dados(email: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT nome, telefone, email, password FROM cliente WHERE email = %s"

        cursor.execute(sql, (email,))
        usuario = cursor.fetchone()

        print("\n===== MEUS DADOS =====")
        print(f"Nome: {usuario[0]}")
        print(f"Telefone: {usuario[1]}")
        print(f"E-mail: {usuario[2]}")
        print(f"Senha: {usuario[3]}")

    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()




def atualizar_dados(email: str):
    con = criar_conexao()
    cursor = con.cursor()

    try:
        con = criar_conexao()
        cursor = con.cursor()

        while True:
            try:
                print("\n===== ATUALIZAR MEUS DADOS =====")
                print("1 - Atualizar nome")
                print("2 - Atualizar telefone")
                print("3 - Atualizar e-mail")
                print("4 - Atualizar senha")
                print("0 - Voltar")

                opcao = int(input("Escolha uma opção: "))

                if opcao == 1:
                    novo_nome = input("Digite o novo nome: ")

                    sql = "UPDATE cliente SET nome = %s WHERE email = %s"
                    cursor.execute(sql, (novo_nome, email))

                elif opcao == 2:
                    novo_telefone = input("Digite seu novo número de telefone: ")

                    sql = "UPDATE cliente SET telefone = %s WHERE email = %s"
                    cursor.execute(sql, (novo_telefone, email))

                elif opcao == 3:
                    novo_email = input("Digite seu novo e-mail: ")

                    sql = "UPDATE cliente SET email = %s WHERE email = %s"
                    cursor.execute(sql, (novo_email, email))

                    if cursor.rowcount > 0:
                        email = novo_email
                        con.commit()
                        print("E-mail atualizado com sucesso!")
                        print("Novo e-mail:", email)
                    else:
                        con.rollback()
                        print("E-mail antigo não encontrado!")

                    continue

                elif opcao == 4:
                    nova_senha = pwinput.pwinput("Digite uma nova senha: ")

                    sql = "UPDATE cliente SET password = %s WHERE email = %s"
                    cursor.execute(sql, (nova_senha, email))

                elif opcao == 0:
                    return email

                else:
                    print("Digite uma opção válida!")
                    continue

                if cursor.rowcount > 0:
                    con.commit()
                    print("Dados atualizados com sucesso!")
                else:
                    con.rollback()
                    print("Não foi possível atualizar os dados.")

            except ValueError:
                print("Digite apenas números para a opção!")

            except Exception as e:
                con.rollback()
                print(f"Erro ao atualizar dados: {e}")

    finally:
            cursor.close()
            con.close()





def excluir_clientee(email:str, password: str):
    con = criar_conexao()
    cursor = con.cursor()

    try:
        list_client()


        id_cliente = int(input("Digite o ID do cliente: "))
        
        cursor.execute("""
            SELECT id_cliente, nome, email
            FROM cliente
            WHERE id_cliente = %s
        """, (id_cliente,))

        cliente = cursor.fetchone()

        if cliente is None:
            print("Cliente não encontrado!")
            return

        
        cursor.execute("""
            SELECT COUNT(*)
            FROM venda
            WHERE id_cliente = %s
        """, (id_cliente,))

        vendas = cursor.fetchone()[0]

        if vendas > 0:
            print("\nNão é possível excluir este cliente!")
            print(f"Existem {vendas} venda(s) vinculada(s) a ele.")
            return

        # Exclui o cliente
        cursor.execute("""
            DELETE FROM cliente
            WHERE id_cliente = %s
        """, (id_cliente,))

        con.commit()

        print("\n╔══════════════════════════════════════════╗")
        print("║             CLIENTE EXCLUÍDO!            ║")
        print("╠══════════════════════════════════════════╣")
        print(f"║ ID:      {cliente[0]}")
        print(f"║ Cliente: {cliente[1]}")
        print(f"║ E-mail:  {cliente[2]}")
        print("╚══════════════════════════════════════════╝")

    except Exception as erro:
        con.rollback()
        print(f"Erro ao excluir cliente: {erro}")

    finally:
        cursor.close()
        con.close()





def excluir_perfil(email, password):
    con = criar_conexao()
    cursor = con.cursor()


    
    cursor.execute(
        "DELETE FROM usuarios WHERE email = %s AND senha = %s",
        (email, password)
    )

    con.commit()

    excluidos = cursor.fetchone()

    if excluidos and checar_password(password, bytes(excluidos[4])):
        print("Excluido com sucesso")
    cursor.close()
    con.close()

    return excluidos > 0