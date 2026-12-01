import flet as ft
from src.model.equipamento_model import Equipamento
from src.model.alocacao_model import Alocacao

class AlocacaoEquipamentosView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina
        self.route = "/alocacao"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        tabela = ft.DataTable( #Tabela
                    columns=[
                        ft.DataColumn(label=ft.Text("Numero_Serie")),
                        ft.DataColumn(label=ft.Text("Status")),
                        ft.DataColumn(label=ft.Text("Alocado Para:")),
                        ft.DataColumn(label=ft.Text("Alocação")),
                    ],
                    rows=[],
                ) 

        def bloquinho_alocar(dados: dict):
            serie_selecionada = dados.get("numero_serie", "")

            campo_alocado_para = ft.TextField(
                label = "Alocado para (Nome/Login)",
                value = dados.get("alocado_para", ""),
                border_color="#090036",
            )

            campo_status = ft.Dropdown(
                label = "Status",
                value = dados.get("status"),
                options=[
                    ft.dropdown.Option("Disponível"),
                    ft.dropdown.Option("Alocado"),
                ],
            )

            def fechar_bloquinho(e=None):
                bloquinho.open = False
                self.pagina.update()
            
            def salvar_alocacao():
                if not campo_alocado_para.value:
                    self.pagina.show_dialog(
                        ft.SnackBar(ft.Text("Informe para quem será alocado, por favor!", color="#ffffff"), bgcolor="#090036")
                    )
                    self.pagina.update()

            usuario = self.pagina.session.store.get("usuario_logado") or {}
            login_usuario = usuario.get("login") or usuario.get("Login")

            sucesso = Alocacao().alocar(
                numero_serie=serie_selecionada,
                login=login_usuario,
                alocado_para=campo_alocado_para.value,
                status=campo_status.value,
            )

            if sucesso:
                fechar_bloquinho()
                atualizar_lista()
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Alocação atualizada com sucesso!", color="#ffffff"), bgcolor="#160377"))
            else:
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao salvar alocação!", color="#ffffff"), bgcolor="#090036"))
                self.pagina.update()

            bloquinho = ft.AlertDialog(
                modal=True,
                title=ft.Text(f"Alocar Equipamento #{serie_selecionada}"),
                content=ft.Column(
                    tight=True,
                    controls=[
                        campo_alocado_para,
                        campo_status,
                    ],
                ),
                actions=[
                    ft.TextButton("Cancelar", on_click=fechar_bloquinho),
                    ft.ElevatedButton(
                        "Salvar",
                        bgcolor="#090036",
                        color="#ffffff",
                        on_click=salvar_alocacao,
                    ),
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )

            self.pagina.show_dialog(bloquinho)
            self.pagina.update()
            

        def atualizar_lista():
            tabela.rows.clear() # Limpa as linhas da tabela

            usuario = self.pagina.session.store.get("usuario_logado") or {} # Busca tanto o login quanto o usuario (melhor jeito, mais fácil)
            login_usuario = usuario.get("login") or usuario.get("Login")

            equipam = Alocacao.recuperar_alocacao(login_usuario) # No recuperar_todos ele pede justamente o login

            if equipam: 
                for eq in equipam: # Para cada item da categoria
                    serie_atual = eq.get("numero_serie", "")
                    status_atual = eq.get("status") or "Disponível"
                    alocado_para = eq.get("alocado_para") or "Ninguém"
                    
                    botao_alocar = ft.IconButton( # Botao de excluir
                        icon=ft.Icons.BOOKMARKS_ROUNDED,
                        icon_color="blue",
                        tooltip="Alocar Equipamento",
                        on_click=lambda e, dados=eq: bloquinho_alocar(dados),
                    )

                    tabela.rows.append( 
                        ft.DataRow(
                            cells=[
                                ft.DataCell(ft.Text(str(serie_atual))),
                                ft.DataCell(ft.Text(str(status_atual))),
                                ft.DataCell(ft.Text(str(login_usuario))),
                                ft.DataCell(botao_alocar),
                            ]
                        )
                    )

            self.pagina.update()  

        self.controls = [
            ft.Column( # Column = organiza os elementos um abaixo do outro
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Todos os Equipamentos", size=24, weight=ft.FontWeight.BOLD),
                        ft.Row(
                            scroll = ft.ScrollMode.AUTO,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                tabela,
                            ],
                        ),
                    ],
                )
            ]

        atualizar_lista() # atualiza so por precaução, e para funcionar certinho