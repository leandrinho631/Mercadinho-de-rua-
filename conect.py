import psycopg2

def criar_conexao():
    try:
        con = psycopg2.connect(
            host = "localhost",
            port = "5432",
            database = "mercado de rua",
            user = "postgres",
            password = "Noturno2pp@"
        )
        return con
    
    except Exception as e:
        print(f"O erro foi {e}")





    