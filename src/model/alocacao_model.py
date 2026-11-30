from src.database.conexao import Conexao

class Alocacao:
    def __init__(self):
        pass

    @staticmethod
    def recuperar_alocacao (numero_serie:str) -> list[dict]:
        conexao, cursor = Conexao().conectar() 

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
                print("Erro ao tentar conectar!")
                return []

        try:
            cursor.execute("""
                            SELECT numero_serie, login, alocado_para, status FROM tb_alocacao
                            WHERE numero_serie = %s;
                            """, 
                            [numero_serie])
            
            resultado = cursor.fetchall() #retorna uma linha, ou seja uma pessoa apenas --> seria um fletchall, se retornasse mais de uma pessoa

            conexao.close()

            return resultado
            
        except Exception as e:
            print(f"ERRO AO TENTAR RECUPERAR: {e}")
            return []
