from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar (login:str, senha:str) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
            print("Erro ao tentar conectar!")
            return False
    
        try:
            cursor.execute("""
                                INSERT INTO tb_usuarios (login, senha)  
                                VALUES (%s, %s);
                                """, #segue a mesma ordem que
                                [login, senha]) #esse aqui --> login = login & senha = senha
            conexao.commit()
            conexao.close()

            return True
        
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return False