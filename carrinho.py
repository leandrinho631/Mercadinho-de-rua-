from config.conect import criar_conexao
from services.client import login, inserir_usuario
from services.produtos import listar_produtos


def adicionar_carrinho(email):
        
    con = criar_conexao()
    cursor = con.cursor()
    try:

        sql = "SELECT id_cliente FROM cliente WHERE email = %s"
        cursor.execute(sql, (email,))
        cliente = cursor.fetchone()

        if cliente is None:
            print("Cliente não encontrado!")
            return

        id_cliente = cliente[0]

        sql = "SELECT id_carrinho FROM carrinho WHERE id_cliente = %s"
        cursor.execute(sql, (id_cliente,))
        carrinho = cursor.fetchone()

        # Criar carrinho se não existir
        if carrinho is None:
            sql = """
                INSERT INTO carrinho (id_cliente)
                VALUES (%s)
                RETURNING id_carrinho
            """
            cursor.execute(sql, (id_cliente,))
            carrinho = cursor.fetchone()

        id_carrinho = carrinho[0]

        # Listar produtos
        listar_produtos()

        id_produto = int(input("Digite o ID do produto: "))
        quantidade = int(input("Digite a quantidade: "))

        if quantidade <= 0:
            print("Digite uma quantidade válida!")
            return

        # Verificar produto e estoque
        sql = """
            SELECT nome, quantidade_estoque, preco
            FROM produto
            WHERE id_produto = %s
        """
        cursor.execute(sql, (id_produto,))
        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado!")
            return

        if quantidade > produto[1]:
            print("Quantidade maior que o estoque disponível!")
            return

        
        sql = """
            INSERT INTO item_carrinho
            (id_carrinho, id_produto, quantidade)
            VALUES (%s, %s, %s)
            ON CONFLICT (id_carrinho, id_produto)
            DO UPDATE SET quantidade =
                item_carrinho.quantidade + EXCLUDED.quantidade
        """

        cursor.execute(sql, (id_carrinho, id_produto, quantidade))
        con.commit()

        print(f"{produto[0]} adicionado ao carrinho!")
        print(f"Quantidade: {quantidade}")

    except ValueError:
        if con:
            con.rollback()
        print("Digite apenas números!")

    except Exception as e:
        if con:
            con.rollback()
        print(f"Erro: {e}")

    finally:
        cursor.close()
        con.close()


def visualizar_carrinho(email):
    con = criar_conexao()
    cursor = con.cursor()

    try:
        con = criar_conexao()
        cursor = con.cursor()

        sql = """
            SELECT
                p.id_produto,
                p.nome,
                p.preco,
                ic.quantidade,
                (p.preco * ic.quantidade) AS subtotal
            FROM cliente c
            INNER JOIN carrinho ca
                ON c.id_cliente = ca.id_cliente
            INNER JOIN item_carrinho ic
                ON ca.id_carrinho = ic.id_carrinho
            INNER JOIN produto p
                ON ic.id_produto = p.id_produto
            WHERE c.email = %s
        """

        cursor.execute(sql, (email,))
        produtos = cursor.fetchall()

        if not produtos:
            print("Seu carrinho está vazio!")
            return

        total = 0

        print("\n========== MEU CARRINHO ==========")

        for produto in produtos:
            print(f"\nID: {produto[0]}")
            print(f"Produto: {produto[1]}")
            print(f"Preço: R$ {produto[2]:.2f}")
            print(f"Quantidade: {produto[3]}")
            print(f"Subtotal: R$ {produto[4]:.2f}")

            total += produto[4]

        print("\n==================================")
        print(f"TOTAL: R$ {total:.2f}")
        print("==================================")

    except Exception as e:
        print(f"Erro ao visualizar carrinho: {e}")

    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()



def remover_carrinho(email):
    con = criar_conexao()
    cursor = con.cursor()

    try:

        
        sql = "SELECT id_cliente FROM cliente WHERE email = %s"
        cursor.execute(sql, (email,))
        cliente = cursor.fetchone()

        if cliente is None:
            print("Cliente não encontrado!")
            return

        id_cliente = cliente[0]

        
        sql = """
            SELECT p.id_produto, p.nome, ic.quantidade
            FROM carrinho c
            INNER JOIN item_carrinho ic
                ON c.id_carrinho = ic.id_carrinho
            INNER JOIN produto p
                ON ic.id_produto = p.id_produto
            WHERE c.id_cliente = %s
        """

        cursor.execute(sql, (id_cliente,))
        produtos = cursor.fetchall()

        if not produtos:
            print("Seu carrinho está vazio!")
            return

        print("\n========== MEU CARRINHO ==========")

        for produto in produtos:
            print(f"ID: {produto[0]} | Produto: {produto[1]} | Quantidade: {produto[2]}")

        id_produto = int(input("\nDigite o ID do produto: "))

        # Buscar quantidade atual
        sql = """
            SELECT ic.quantidade
            FROM item_carrinho ic
            INNER JOIN carrinho c
                ON ic.id_carrinho = c.id_carrinho
            WHERE c.id_cliente = %s
            AND ic.id_produto = %s
        """

        cursor.execute(sql, (id_cliente, id_produto))
        item = cursor.fetchone()

        if item is None:
            print("Produto não encontrado no carrinho!")
            return

        quantidade_atual = item[0]

        print(f"Quantidade atual no carrinho: {quantidade_atual}")

        quantidade_remover = int(
            input("Quantas unidades deseja remover? ")
        )

        if quantidade_remover <= 0:
            print("Digite uma quantidade válida!")
            return

        if quantidade_remover > quantidade_atual:
            print("Você não pode remover mais do que possui no carrinho!")
            return

        nova_quantidade = quantidade_atual - quantidade_remover

        if nova_quantidade == 0:
            sql = """
                DELETE FROM item_carrinho
                WHERE id_carrinho IN (
                    SELECT id_carrinho
                    FROM carrinho
                    WHERE id_cliente = %s
                )
                AND id_produto = %s
            """
            cursor.execute(sql, (id_cliente, id_produto))

            print("Produto removido completamente do carrinho!")

        else:
            sql = """
                UPDATE item_carrinho
                SET quantidade = %s
                WHERE id_carrinho IN (
                    SELECT id_carrinho
                    FROM carrinho
                    WHERE id_cliente = %s
                )
                AND id_produto = %s
            """

            cursor.execute(
                sql,
                (nova_quantidade, id_cliente, id_produto)
            )

            print(f"Quantidade atualizada: {nova_quantidade} unidades!")

        con.commit()
        print("Carrinho atualizado com sucesso!")

    except ValueError:
        if con:
            con.rollback()
        print("Digite apenas números!")

    except Exception as e:
        if con:
            con.rollback()
        print(f"Erro ao remover produto: {e}")

    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def finalizar_compra(email):
    con = None
    cursor = None

    try:
        con = criar_conexao()
        cursor = con.cursor()

        # Buscar cliente
        sql = "SELECT id_cliente FROM cliente WHERE email = %s"
        cursor.execute(sql, (email,))
        cliente = cursor.fetchone()

        if cliente is None:
            print("Cliente não encontrado!")
            return

        id_cliente = cliente[0]

        # Buscar produtos do carrinho e bloquear estoque
        sql = """
            SELECT
                p.id_produto,
                p.nome,
                p.preco,
                p.quantidade_estoque,
                ic.quantidade
            FROM carrinho c
            INNER JOIN item_carrinho ic
                ON c.id_carrinho = ic.id_carrinho
            INNER JOIN produto p
                ON ic.id_produto = p.id_produto
            WHERE c.id_cliente = %s
            FOR UPDATE OF p
        """

        cursor.execute(sql, (id_cliente,))
        produtos = cursor.fetchall()

        if not produtos:
            print("Seu carrinho está vazio!")
            return

        # Verificar estoque e calcular total
        total = 0

        for produto in produtos:
            id_produto = produto[0]
            nome = produto[1]
            preco = produto[2]
            estoque = produto[3]
            quantidade = produto[4]

            if quantidade <= 0:
                print(f"Quantidade inválida para {nome}!")
                return

            if quantidade > estoque:
                print(f"\nEstoque insuficiente para {nome}!")
                print(f"Estoque disponível: {estoque}")
                print(f"Quantidade solicitada: {quantidade}")
                return

            total += preco * quantidade

        # Registrar a venda
        sql = """
            INSERT INTO venda (valor_total, id_cliente)
            VALUES (%s, %s)
            RETURNING id_venda
        """

        cursor.execute(sql, (total, id_cliente))
        venda = cursor.fetchone()
        id_venda = venda[0]

        # Registrar cada produto e atualizar estoque
        for produto in produtos:
            id_produto = produto[0]
            nome = produto[1]
            preco = produto[2]
            quantidade = produto[4]

            # Atualizar estoque
            sql = """
                UPDATE produto
                SET quantidade_estoque = quantidade_estoque - %s
                WHERE id_produto = %s
                AND quantidade_estoque >= %s
            """

            cursor.execute(sql, (quantidade, id_produto, quantidade))

            if cursor.rowcount == 0:
                raise Exception(f"Estoque insuficiente para {nome}!")

            # Registrar item da venda
            sql = """
                INSERT INTO item_venda
                (quantidade, preco_unitario, id_venda, id_produto)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                sql,
                (quantidade, preco, id_venda, id_produto)
            )

        # Limpar os produtos do carrinho
        sql = """
            DELETE FROM item_carrinho
            WHERE id_carrinho IN (
                SELECT id_carrinho
                FROM carrinho
                WHERE id_cliente = %s
            )
        """

        cursor.execute(sql, (id_cliente,))

        # Confirmar todas as operações
        con.commit()

        print("\n╔══════════════════════════════════════════╗")
        print("║          COMPRA FINALIZADA!              ║")
        print("╠══════════════════════════════════════════╣")
        print(f"║ Código da venda: {id_venda}")

        for produto in produtos:
            print(f"║ {produto[1]} - {produto[4]} unidades")

        print("╠══════════════════════════════════════════╣")
        print(f"║ VALOR TOTAL: R$ {total:.2f}")
        print("╚══════════════════════════════════════════╝")

        print("\nSeu carrinho foi esvaziado!")

    except Exception as e:
        if con:
            con.rollback()

        print(f"Erro ao finalizar compra: {e}")

    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()