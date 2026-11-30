from src.database.conexao import Conexao


class Equipamento:
    def __init__(self):
        pass

    @staticmethod
    def adicionar (numero_serie:str, login:str, nome_equipamento:str, categoria:str, data_aquisicao:str) -> int:
        conexao, cursor = Conexao().conectar()

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
                print("Erro ao tentar conectar!")
                return None
        
        try:
            cursor.execute("""
                            INSERT INTO tb_equipamento (numero_serie, login, nome_equipamento, categoria, data_aquisicao)  
                            VALUES (%s, %s);
                            """, 
                            [numero_serie, login, nome_equipamento, categoria, data_aquisicao])

            id_equipamento = cursor.lastrowid #id do novo equipamento adicionado

            conexao.commit()
            conexao.close()

            return id_equipamento
                    
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def recuperar_todos (numero_serie:str) -> list[dict]:
        conexao, cursor = Conexao().conectar() 

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
                print("Erro ao tentar conectar!")
                return []

        try:
            cursor.execute("""
                            SELECT numero_serie, login, nome_equipamento, categoria, data_aquisicao FROM tb_equipamento
                            WHERE numero_serie = %s;
                            """, 
                            [numero_serie])
            
            resultado = cursor.fetchall() #retorna uma linha, ou seja uma pessoa apenas --> seria um fletchall, se retornasse mais de uma pessoa

            conexao.close()

            return resultado
            
        except Exception as e:
            print(f"ERRO AO TENTAR RECUPERAR: {e}")
            return []

    @staticmethod
    def excluir (numero_serie:str) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
                print("Erro ao tentar conectar!")
                return False
        
        try:
            cursor.execute("""
                            DELETE FROM tb_equipamento
                            WHERE numero_serie = %s;
                            """, 
                            [numero_serie])
            
            conexao.commit()
            conexao.close()

            return True
            
        except Exception as e:
            print(f"ERRO AO EXCLUIR: {e}")
            return False