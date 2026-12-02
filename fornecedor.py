from config.conect import criar_conexao
from services.produtos import listar_produtos, registrar_produtos


def cadastrar_fornecedor(nome: str, telefone: int, cnpj: str):
    con = criar_conexao()
    cursor = con.cursor()

    try:
    
        sql = "INSERT INTO fornecedor(nome, telefone, cnpj) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nome, telefone, cnpj))
        con.commit()
        
        print("Fornecedor cadastrado com sucesso!")

    except Exception as e:
        print(e)
    finally:
        con.close()
        cursor.close()
    
def listar_fornecedor():
    con = criar_conexao()
    cursor = con.cursor()
    try:
        sql = "SELECT * FROM fornecedor"
        cursor.execute(sql)

        fornecedores = cursor.fetchall()

        for fornecedor in fornecedores:
            print(f"ID {fornecedor[0]} | Nome: {fornecedor[1]} | CNPJ: {fornecedor[3]}")

    except Exception as e:
        print(e)
    finally:
        con.close()
        cursor.close()



def relacionar_fornecedor_produto():
    con = criar_conexao()
    cursor = con.cursor()

    try:
        print("\n===== RECEBER PRODUTOS DO FORNECEDOR =====")

        listar_fornecedor()

        id_fornecedor = int(input("ID do fornecedor: "))

        listar_produtos()

        id_produto = int(input("ID do produto: "))
        quantidade = int(input("Quantidade fornecida: "))

        if quantidade <= 0:
            print("A quantidade deve ser maior que zero!")
            return

      
        cursor.execute(
            "SELECT nome FROM fornecedor WHERE id_fornecedor = %s",
            (id_fornecedor,)
        )
        fornecedor = cursor.fetchone()

        if fornecedor is None:
            print("Fornecedor não encontrado!")
            return

        # Atualizar estoque do produto
        sql = """
            UPDATE produto
            SET quantidade_estoque =
                COALESCE(quantidade_estoque, 0) + %s
            WHERE id_produto = %s
            RETURNING nome, quantidade_estoque
        """

        cursor.execute(sql, (quantidade, id_produto))
        produto = cursor.fetchone()

        if produto is None:
            con.rollback()
            print("Produto não encontrado!")
            return

       
        sql = """
            INSERT INTO fornecedor_produto
            (id_fornecedor, id_produto, quantidade_fornecida)
            VALUES (%s, %s, %s)
            ON CONFLICT (id_fornecedor, id_produto)
            DO UPDATE SET
                quantidade_fornecida =
                fornecedor_produto.quantidade_fornecida
                + EXCLUDED.quantidade_fornecida
        """

        cursor.execute(sql,(id_fornecedor, id_produto, quantidade))

        con.commit()

        print("\n===== FORNECIMENTO REGISTRADO =====")
        print(f"Fornecedor: {fornecedor[0]}")
        print(f"Produto: {produto[0]}")
        print(f"Quantidade recebida: {quantidade}")
        print(f"Novo estoque: {produto[1]}")

    except ValueError:
        con.rollback()
        print("Digite apenas números!")

    except Exception as e:
        con.rollback()
        print("ERRO AO REGISTRAR FORNECIMENTO:", e)

    finally:
        cursor.close()
        con.close()
