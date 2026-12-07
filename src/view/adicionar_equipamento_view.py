import flet as ft
from src.model.equipamento_model import Equipamento
from src.model.alocacao_model import Alocacao
from datetime import datetime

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
            spacing=8,  # Define 8 pixels de distância vertical entre os textos
            scroll=ft.ScrollMode.AUTO,
            height=200,
        )

        # Função do DELETE no banco e atualiza a lista
        def excluir_equipamento(numero_serie: str):
            verifica_conexao_alocacao = Alocacao.verificar_vinculo(numero_serie=numero_serie)

            if Equipamento.excluir(numero_serie):
                atualizar_lista()
                if verifica_conexao_alocacao:
                    self.pagina.show_dialog(ft.SnackBar(ft.Text("Este equipamento tem conexão com alguma pessoa, por isso ambos foram excluídos!", color="#ffffff"), bgcolor="#090036"))
                else:
                    self.pagina.show_dialog(ft.SnackBar(ft.Text("Equipamento excluído com sucesso!", color="#ffffff"), bgcolor="#160377"))
            else:
                self.pagina.show_dialog(ft.SnackBar(ft.Text("Não foi possível excluir!", color="#ffffff"), bgcolor="#090036"))

            self.pagina.update()

        # Função que busca tudo que tem no banco de dados e acrescenta também
        def atualizar_lista():
            lista_historico.controls.clear() # Limpa

            usuario = self.pagina.session.store.get("usuario_logado") or {} # Busca tanto o login quanto o usuario (melhor jeito, mais fácil)
            login_usuario = usuario.get("login") or usuario.get("Login")

            equipam = Equipamento.recuperar_todos(login_usuario) # No recuperar_todos ele pede justamente o login

            if equipam: 
                for eq in equipam: # Para cada item da categoria
                    serie_atual = eq.get("numero_serie", "")
                    nome_atual = eq.get("nome_equipamento", "Sem nome") # Busca igual no Banco de Dados
                    cat_atual = eq.get("categoria", "")
                    data_banco = eq.get("data_aquisicao") 

                    data_atual = (data_banco.strftime("%d/%m/%Y") if data_banco else "00/00/0000")  # Transforma para 00/00/0000
                    
                    lista_historico.controls.append(
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(f"# Número: {serie_atual} | Nome: {nome_atual} | Categoria: {cat_atual} | Data: {data_atual};",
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

            self.pagina.update()

        atualizar_lista()

        container = ft.Container(
            width=720,
            padding=15,
            content=ft.Column(
                controls=[
                    ft.Text("Histórico de Equipamentos", size=16, weight=ft.FontWeight.BOLD), 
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
                try:
                    data = datetime.strptime(data, "%d/%m/%Y").strftime("%Y-%m-%d") # Transforma a data para o jeito certo
                    data_valida = True
                except ValueError:
                    data_valida = False
                    self.page.show_dialog(
                        ft.SnackBar(ft.Text("Formato inválido! Use a data DD/MM/AAAA.",color="#ffffff"), bgcolor="#090036",))
                    self.page.update()

                if data_valida: # Se for True
                    usuario = self.pagina.session.store.get("usuario_logado")
                    login_usuario = usuario["login"] if usuario else None

                    resultado = Equipamento().adicionar(numero, login_usuario, nome, cat, data) 
                    if resultado is None: # Se não funcionar o código de cima
                        self.page.show_dialog(ft.SnackBar(ft.Text("Erro ao salvar ou login inexistente!", color="#ffffff"), bgcolor="#090036",))

                    else: # Se o código acima funcionar
                        # reset #
                        numeroserie.value = ""  
                        nomeequipamento.value = ""
                        categoria.value = ""
                        dataaquisicao.value = ""

                        self.pagina.show_dialog(ft.SnackBar(ft.Text("Equipamento salvo com sucesso!", color="#ffffff"),bgcolor="#160377",))
                        
                        atualizar_lista() # Carrega os dados do banco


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
