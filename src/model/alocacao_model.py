from src.database.conexao import Conexao

class Alocacao:
    def __init__(self):
        pass

    @staticmethod
    def recuperar_alocacao (login:str) -> list[dict]:
        conexao, cursor = Conexao().conectar() 

        if not conexao: #Se a conexao estiver vazia, ou seja é = None / 0
                print("Erro ao tentar conectar!")
                return []

        try:
            cursor.execute("""
                            SELECT numero_serie, login, alocado_para, status FROM tb_alocacao
                            WHERE login = %s;
                            """, 
                            [login])
            
            resultado = cursor.fetchall() #retorna uma linha, ou seja uma pessoa apenas --> seria um fletchall, se retornasse mais de uma pessoa

            conexao.close()

            return resultado
            
        except Exception as e:
            print(f"ERRO AO TENTAR RECUPERAR: {e}")
            return []

    @staticmethod
    def alocar(numero_serie: str, login: str, alocado_para: str, status: str) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao tentar conectar!")
            return False

        # Para ver se essa serie realmente existe
        cursor.execute("""
                SELECT numero_serie
                FROM tb_alocacao 
                WHERE numero_serie = %s; 
                """,
                [numero_serie]
            )
        existe = cursor.fetchone()  

        if existe: # Se existir pode alterar esses valores
            cursor.execute("""
                UPDATE tb_alocacao
                SET login = %s, alocado_para = %s, status = %s
                WHERE numero_serie = %s;
                """, 
                [login, alocado_para, status, numero_serie]
            )
        else: # Se não existir pode aloque esses valores
            cursor.execute("""
                INSERT INTO tb_alocacao (numero_serie, login, alocado_para, status)
                VALUES (%s, %s, %s, %s);
                """, 
                [numero_serie, login, alocado_para, status]
            )

        conexao.commit()
        conexao.close()
        return True


    @staticmethod
    def verificar_vinculo(numero_serie: str = None, alocado_para: str = None) -> list[dict]: # Com o None da para passar só a pessoa ou só a série
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao tentar conectar!")
            return []

        try:
            # Se mandou o equipamento, procura ele na tabela
            if numero_serie:
                cursor.execute("""
                            SELECT alocado_para FROM tb_alocacao
                            WHERE numero_serie = %s;
                            """, 
                        [numero_serie])

            # Se mandou a pessoa, procura ela na tabela
            elif alocado_para:
                cursor.execute("""
                            SELECT numero_serie FROM tb_alocacao 
                            WHERE alocado_para = %s;
                            """, 
                        [alocado_para])

            resultado = cursor.fetchall()
            conexao.close()
            return resultado

        except Exception as e: # manda direto o erro
            print(f"ERRO AO VERIFICAR: {e}")
            return []