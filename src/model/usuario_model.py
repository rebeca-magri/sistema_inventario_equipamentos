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
                                INSERT INTO tb_usuario (login, senha)  
                                VALUES (%s, %s);
                                """, #segue a mesma ordem que
                                [login, senha]) #esse aqui --> login = login & senha = senha
            conexao.commit()
            conexao.close()

            return True
        
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return False

    @staticmethod
    def verificar (login:str, senha:str) -> dict:
        conexao, cursor = Conexao().conectar()

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
            print("Erro ao tentar conectar!")
            return None

        try:
            cursor.execute("""
                            SELECT login, senha FROM tb_usuarios
                            WHERE login = %s
                            AND senha = %s;
                            """, #segue a mesma ordem que
                            [login, senha])
            
            resultado = cursor.fetchone() #retorna uma linha, ou seja uma pessoa apenas --> seria um fletchall, se retornasse mais de uma pessoa

            conexao.close()
            return resultado

        except Exception as e:
            print(f"ERRO AO VERIFICAR: {e}")
            return False

