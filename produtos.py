from config.conect import criar_conexao



def registrar_produtos():
    try: 
        con = criar_conexao()
        cursor = con.cursor()

      
        while True:
            nome_produto = input("Digite o nome do produto: ").strip()

            if len(nome_produto) < 3:
                print("O nome deve ter pelo menos 3 caracteres!")
                con.rollback()
                continue

            if not nome_produto.replace(" ", "").isalpha():
                print("Digite apenas letras no nome do produto!")
                con.rollback()
                continue

            break

        while True:
            try:
                qtd = int(input("Digite a quantidade: "))

                if qtd <= 0:
                    print("Digite uma quantidade maior que 0!")
                    continue

                break

            except ValueError:
                print("Digite apenas números inteiros!")

        while True:
            try:
                preco = float(input("Preço: R$ "))

                if preco <= 0:
                    print("Digite um preço maior que 0!")
                    continue

                break

            except ValueError:
                print("Digite um preço válido!")
        

        sql = "INSERT INTO produto(nome, quantidade_estoque, preco) VALUES (%s, %s, %s) RETURNING id_produto"
        cursor.execute(sql, (nome_produto, qtd, preco))
        con.commit()

        

        if qtd <= 0:
            print("Digite uma quantidade maior que 0")
            con.rollback()
            return
        
        if len(nome_produto) <= 3:
            print("O nome do produto tem que ter mais de 3 caracteres")
            con.rollback()
            return
            
        if preco <= 0:
            print("Digite um preço maior que 0")
            con.rollback()
            return

            
        resultado = cursor.fetchone()

        print("\n╔══════════════════════════════════════════════════╗")
        print("║             PRODUTO CADASTRADO!                  ║")
        print("╠══════════════════════════════════════════════════╣")
        print(f"║  Código:     {resultado[0]}")
        print(f"║  Produto:    {nome_produto}")
        print(f"║  Quantidade: {qtd}")
        print(f"║  Preço:      R$ {preco:.2f}")
        print("╚══════════════════════════════════════════════════╝")
        print("Produto registrado com sucesso!")

    except Exception as e:
        print(e)
    finally:
        con.close()
        cursor.close()


def listar_produtos():
    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = "SELECT * FROM produto ORDER BY nome ASC"
        cursor.execute(sql)
        produtos = cursor.fetchall()

        for produto in produtos:
            print(f"ID {produto[0]} | Produto: {produto[1]} | Estoque: {produto[2]} | Preço: {produto[3]}")
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        con.close()







def buscar_produto(id_produto):
    """Retorna (nome, estoque, preco) ou None se não existir."""
    con = criar_conexao()
    cursor = con.cursor()
    try:
        sql = "SELECT nome, quantidade_estoque, preco FROM produto WHERE id_produto = %s"
        cursor.execute(sql,(id_produto))
        return cursor.fetchone()
    
    except Exception as e:
        print(e)
    finally:
            cursor.close()
            con.close()



def excluir_produto():
    con = criar_conexao()
    cursor = con.cursor()

    try:
        listar_produtos()

        produto_exc = int(input("Digite o ID do produto que deseja excluir: "))

        if produto_exc <= 0:
            print("O ID tem que ser maior que 0!")
            return

        sql = "DELETE FROM produto WHERE id_produto = %s"
        cursor.execute(sql, (produto_exc,))

        if cursor.rowcount > 0:
            con.commit()
            print("Produto excluído com sucesso!")
        else:
            con.rollback()
            print("Produto não encontrado!")

    except ValueError:
        print("Digite um ID válido!")

    except Exception as e:
        con.rollback()
        print(f"Erro ao excluir produto: {e}")

    finally:
        cursor.close()
        con.close()