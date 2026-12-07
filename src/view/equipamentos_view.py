import flet as ft
from src.model.equipamento_model import Equipamento
from src.model.alocacao_model import Alocacao

class EquipamentosView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina
        self.route = "/todos_equipamentos"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        tabela = ft.DataTable( #Tabela
                    columns=[
                        ft.DataColumn(label=ft.Text("Numero_Serie")),
                        ft.DataColumn(label=ft.Text("Login")),
                        ft.DataColumn(label=ft.Text("Nome_Equipamento")),
                        ft.DataColumn(label=ft.Text("Categoria")),
                        ft.DataColumn(label=ft.Text("Data_Aquisição")),
                        ft.DataColumn(label=ft.Text("Deletar")),
                    ],
                    rows=[],
                )

        # Função do DELETE no banco e atualiza a lista
        def excluir_equipamento(numero_serie:str):
            verifica_conexao_alocacao = Alocacao.verificar_vinculo(numero_serie=numero_serie) # se a serie estiver de acordo --> serie = serie

            if Equipamento.excluir(numero_serie):
                atualizar_lista()
                if verifica_conexao_alocacao: # Se existir esse vinculo
                    self.pagina.show_dialog(ft.SnackBar(ft.Text("Este equipamento tem conexão com alguma pessoa, por isso ambos foram excluídos!", color="#ffffff"), bgcolor="#090036"))
                else:
                    self.pagina.show_dialog(ft.SnackBar(ft.Text("Equipamento excluído com sucesso!", color="#ffffff"), bgcolor="#160377"))
            else:
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Não foi possível excluir!", color="#ffffff"), bgcolor="#090036"))
            self.pagina.update()

        def atualizar_lista():
            tabela.rows.clear() # Limpa as linhas da tabela

            usuario = self.pagina.session.store.get("usuario_logado") or {} # Busca tanto o login quanto o usuario (melhor jeito, mais fácil)
            login_usuario = usuario.get("login") or usuario.get("Login")

            equipam = Equipamento.recuperar_todos(login_usuario) # No recuperar_todos ele pede justamente o login

            if equipam: 
                for eq in equipam: # Para CADA item da categoria
                    serie_atual = eq.get("numero_serie", "")
                    nome_atual = eq.get("nome_equipamento", "Sem nome") # Busca igual no Banco de Dados
                    cat_atual = eq.get("categoria", "")
                    data_banco = eq.get("data_aquisicao") 

                    data_atual = (data_banco.strftime("%d/%m/%Y") if data_banco else "00/00/0000")  # Transforma para 00/00/0000
                    
                    botao_delete = ft.IconButton( # Botao de excluir
                        icon=ft.Icons.DELETE_OUTLINE,
                        icon_color="red",
                        tooltip="Excluir equipamento",
                        on_click=lambda e, ns=serie_atual: excluir_equipamento(ns),
                        )

                    tabela.rows.append( 
                        ft.DataRow(
                            cells=[
                                ft.DataCell(ft.Text(str(serie_atual))),
                                ft.DataCell(ft.Text(str(login_usuario))),
                                ft.DataCell(ft.Text(str(nome_atual))),
                                ft.DataCell(ft.Text(str(cat_atual))),
                                ft.DataCell(ft.Text(str(data_atual))),
                                ft.DataCell(botao_delete),
                            ]
                        )
                    )

            self.pagina.update()  

        self.controls = [
            ft.Column( # Column = organiza os elementos um abaixo do outro
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Todos os Equipamentos", size=24, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            expand=True,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                tabela,
                            ],
                        ),
                    ],
                )
            ]

        atualizar_lista() # atualiza so por precaução, e para funcionar certinho