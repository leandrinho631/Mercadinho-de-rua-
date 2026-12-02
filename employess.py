from config.conect import criar_conexao
from config.cypt import checar_password, criptografar

def inserir_employees(nome: str, cargo: str, cpf: str, email: str, password: str):
    try:
        con = criar_conexao()
        cursor = con.cursor()

        password = criptografar(password)
        sql = "INSERT INTO funcionarios(nome, cargo, cpf, email, password) VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(sql, (nome, cargo, cpf, email, password))
        con.commit()
        print("Funcionário cadastrado no sistema")
        
    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()


def listar_funcionarios():
    con = criar_conexao()
    cursor = con.cursor()

    try:
        sql = """
            SELECT id_funcionario, nome, cargo, cpf, email
            FROM funcionarios
            ORDER BY id_funcionario
        """

        cursor.execute(sql)
        funcionarios = cursor.fetchall()

        print("\n")
        print("╔══════════════════════════════════════════════════════╗")
        print("║              LISTA DE FUNCIONÁRIOS                   ║")
        print("╚══════════════════════════════════════════════════════╝")

        if not funcionarios:
            print("\n       Nenhum funcionário cadastrado!")
            return

        for funcionario in funcionarios:
            print("\n  ┌────────────────────────────────────────────────┐")
            print(f"  │  ID:       {funcionario[0]}")
            print("  ├────────────────────────────────────────────────┤")
            print(f"  │  Nome:     {funcionario[1]}")
            print(f"  │  Cargo:    {funcionario[2]}")
            print(f"  │  CPF:      {funcionario[3]}")
            print(f"  │  E-mail:   {funcionario[4]}")
            print("  └────────────────────────────────────────────────┘")

        print(f"\n  Total de funcionários cadastrados: {len(funcionarios)}")
        print("\n========================================================")

    except Exception as e:
        print("ERRO AO LISTAR FUNCIONÁRIOS:", e)

    finally:
        cursor.close()
        con.close()


def excluir_funcionario():
    con = criar_conexao()
    cursor = con.cursor()

    try:
        listar_funcionarios()

        id_funcionario = int(input("\nDigite o ID do produto que deseja excluir: "))

        sql = "DELETE FROM funcionarios WHERE id_funcionario = %s RETURNING id_funcionario, nome, email"


        cursor.execute(sql, (id_funcionario,))

        funcionario = cursor.fetchone()

        if funcionario is None:
            print("Esse funcionario não existe!")
            return

        con.commit()

        print("\n╔══════════════════════════════════════════╗")
        print("║           FUNCIONÁRIO EXCLUÍDO!              ║")
        print("╠══════════════════════════════════════════╣")
        print(f"║ ID:  {funcionario[0]}")
        print(f"║ Funcionario: {funcionario[1]}")
        print(f"║ E-mail: {funcionario[2]}")
        print("╚══════════════════════════════════════════╝")

    except ValueError:
        print("Digite apenas números para o ID!")

    except Exception as e:
        print(e)

    finally:
        cursor.close()
        con.close()



