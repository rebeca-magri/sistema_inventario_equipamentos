import flet as ft
from src.model.equipamento_model import Equipamento

class AdicionarEquipamentoView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina
        self.route = "/adicionar_equipamento"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        numeroserie = ft.TextField(
            label="Número da Série",
            hint_text="Ex: 0000-0000",
            width=300,
            )

        nomeequipamento = ft.TextField(
            label="Nome do Equipamento",
            hint_text="Ex: Computador, Impressora, Monitor...",
            width=300
            )

        categoria = ft.TextField(
                    label="Categoria",
                    hint_text="Ex: Notebook Dell, Tablet Samsung Galaxy...",
                    width=300,
                    )

        dataaquisicao = ft.TextField(
                    label="Data da Aquisição",
                    hint_text="Ex: 00/00/0000",
                    width=300,
                    )

        lista_historico = ft.Column(
            spacing=8,
            scroll=ft.ScrollMode.AUTO,
            height=200,
        )

        # Função do DELETE no banco e atualiza a lista
        def excluir_equipamento(numero_serie:int):
            if Equipamento.excluir(numero_serie):
                atualizar_lista()
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Equipamento excluído com sucesso!", color="#ffffff"), bgcolor="#160377"))
                self.pagina.update()
            else:
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Não foi possível excluir!", color="#ffffff"), bgcolor="#090036"),)
                self.pagina.update()

        # Função que busca tudo que tem no banco de dados
        def atualizar_lista():
            lista_historico.controls.clear() # Limpa
            equipam = Equipamento.recuperar_todos(self.login) # Pega todos que seja do numero descrito

            if equipam: 
                for eq in equipam: # Para cada item da categoria
                    serie_atual = eq.get("numero_serie", "")
                    nome_atual = eq.get("nome", "Sem nome")

                    lista_historico.controls.append(
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(f"#{[serie_atual]} - {nome_atual}",
                                size=15),

                                ft.IconButton(
                                    icon=ft.Icons.DELETE_OUTLINE,
                                    icon_color="red",
                                    tooltip="Excluir equipamento", # Texto que aparece quando o mouse passa por cima do ícone
                                    on_click=lambda e, ns=serie_atual: excluir_equipamento(ns), # Ao clicar, chama excluir_equipamento passando o ID exato desta linha
                                ),
                            ],
                        )
                    )
            else:
                lista_historico.controls.append(
                    ft.Text("Nenhum equipamento cadastrado no banco!", color="#777777") 
                )

        container = ft.Container(
            width=720,
            padding=15,
            content=ft.Column(
                controls=[
                    ft.Text("Histórico de Cadastros", size=16, weight=ft.FontWeight.BOLD), 
                    ft.Divider(), #linha divisioria fofa
                    lista_historico,
                ]
            ),
        )

        def salvando():
            numero = numeroserie.value
            nome = nomeequipamento.value
            cat = categoria.value
            data = dataaquisicao.value

            if numero == "" or nome == "" or cat == "" or data == "":
                self.page.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos!", color="#ffffff"), bgcolor="#090036"))
                self.page.update()

            else:
                resultado = Equipamento().adicionar(nome, self.pagina.session.store.get("usuario_logado")["login"]) # Como so queria o login, especifiquei com colchete
                if resultado is None:
                    self.page.show_dialog(ft.SnackBar(ft.Text("Esse login não existe!", color="#ffffff"), bgcolor="#090036"))
                
                usuario = self.pagina.session.get("usuario_logado")
                login_usuario = usuario["login"] if usuario else None

                resultado = Equipamento().adicionar(numero, nome, cat, data, login_usuario)

            if resultado is None:
                self.pagina.open(ft.SnackBar(ft.Text("Erro ao salvar ou login inexistente!", color="#ffffff"), bgcolor="#090036"))
            else:
                numeroserie.value = ""
                nomeequipamento.value = ""
                categoria.value = ""
                dataaquisicao.value = ""

                self.pagina.open(ft.SnackBar(ft.Text("Equipamento salvo com sucesso!", color="#ffffff"), bgcolor="#160377"))
                # Carrega os dados do banco 
                atualizar_lista()


        self.controls = [
            ft.Column( # Column = organiza os elementos um abaixo do outro
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Cadastre o Equipamento", size=24, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            expand=True,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                numeroserie,
                                nomeequipamento,
                                categoria,
                                dataaquisicao,
                                ft.Button("Salvar",
                                          on_click=salvando),
                            ],
                        ),
                        container,
                    ],
                )
            ]
