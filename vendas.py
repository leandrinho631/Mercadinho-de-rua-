from config.conect import criar_conexao
from services.produtos import listar_produtos


def listar_vendas():
    con = criar_conexao()
    cursor = con.cursor()

    try:
        sql = """
            SELECT
        v.id_venda,
        v.data,
        c.nome,
        c.email,
        p.nome,
        iv.quantidade,
        iv.preco_unitario,
        (iv.quantidade * iv.preco_unitario) AS subtotal,
        v.valor_total

        FROM venda v

        LEFT JOIN cliente c
            ON v.id_cliente = c.id_cliente

        LEFT JOIN item_venda iv
            ON v.id_venda = iv.id_venda

        LEFT JOIN produto p
            ON iv.id_produto = p.id_produto

        ORDER BY v.id_venda DESC
        """

        cursor.execute(sql)
        vendas = cursor.fetchall()

        if not vendas:
            print("\nNenhuma venda encontrada!")
            return

        print("\n========== VENDAS REALIZADAS ==========")

        for venda in vendas:
            print("\n========== VENDA ==========")
            print(f"Código: {venda[0]}")
            print(f"Data: {venda[1]}")
            print(f"Cliente: {venda[2]}")
            print(f"E-mail: {venda[3]}")
            print(f"Produto: {venda[4]}")
            print(f"Quantidade: {venda[5]}")
            print(f"Preço unitário: R$ {venda[6]:.2f}")
            print(f"Subtotal: R$ {venda[7]:.2f}")
            print(f"Total: R$ {venda[8]:.2f}")

    except Exception as e:
        print("Erro ao consultar vendas:", e)

    finally:
        cursor.close()
        con.close()


def realizar_compra(email):
    con = criar_conexao()
    cursor = con.cursor()

    while True:
        try:
            print("\n=========== Produtos disponíveis ===========")

            listar_produtos()

            id_produto = int(input("Digite o ID do produto que deseja comprar:"))
            quantidade = int(input("Digite a quantidade: "))

            if quantidade <= 0:
                print("Selecione uma quantidade válida")
                continue

            sql = "SELECT id_cliente FROM cliente WHERE email = %s"
            cursor.execute(sql, (email,))
            cliente = cursor.fetchone()

            if cliente is None:
                print("Cliente não encontrado!")
                continue

            id_cliente = cliente[0]
            
            sql = "SELECT nome, quantidade_estoque, preco FROM produto WHERE id_produto = %s"

            cursor.execute(sql, (id_produto,))
            produto = cursor.fetchone()

            if produto is None:
                print("Produto não encontrado")
                continue
                

            nome = produto[0]
            estoque = produto[1]
            preco = produto[2]

            

            if quantidade > estoque:
                print("\nNão foi possível realizar a compra!")
                print(f"Produto: {nome}")
                print(f"Estoque disponível: {estoque}")
                print("Tente novamente com outra quantidade.")
                continue
                

            total = preco * quantidade

            sql = "UPDATE produto SET quantidade_estoque = quantidade_estoque - %s WHERE id_produto = %s and quantidade_estoque >= %s RETURNING quantidade_estoque" 

            cursor.execute(sql, (quantidade, id_produto, quantidade))

            resultado = cursor.fetchone()

            if resultado is None:
                print("Estoque insuficiente! Tente novamente.")
                continue
                

            novo_estoque = resultado[0]

            # Registrar a venda
            sql = """
            INSERT INTO venda (valor_total, id_cliente)
            VALUES (%s, %s)
            RETURNING id_venda
            """

            cursor.execute(sql, (total, id_cliente))
            venda = cursor.fetchone()
            id_venda = venda[0]

            # Registrar o produto comprado
            sql = """
            INSERT INTO item_venda
            (quantidade, preco_unitario, id_venda, id_produto)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(sql, (quantidade, preco, id_venda, id_produto))

            con.commit()

            print("\nCOMPRA REALIZADA COM SUCESSO!")
            print(f"Produto: {nome}")
            print(f"Quantidade: {quantidade}")
            print(f"Valor total: R$ {total:.2f}")
            print(f"Estoque restante: {novo_estoque}")
            break

        except ValueError:
            print("Digite apenas números!")

        except Exception as e:
            print("Erro:", e)

        finally:
            cursor.close()
            con.close()
