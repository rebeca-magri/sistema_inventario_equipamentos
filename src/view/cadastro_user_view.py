import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina
        self.route = "/cadastro"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        titulo = ft.Text(value="Cadastro de Usuário",
                            size=30,
                            font_family = "CustomFont",)
                            
        texto1 = ft.Text(value="Criar Nova Senha",
                            size=20,
                            font_family = "CustomFont",)

        self.caixa_cadastrar_usuario = ft.TextField(label = "Usuário",
                                border_color = "#090036",
                                color = "#090036",
                                width=300,
                                ) 

        self.caixa_cadastrar_senha = ft.TextField(label = "Senha",
                                border_color = "#090036",
                                color = "#090036",
                                width=300,
                                password=True, #deixa a senha com bolinhas
                                can_reveal_password=True, #pode revelar a senha
                                )  

        botao_cadastrar = ft.Button(content = "CADASTRAR", 
                            bgcolor = "#090036",
                            color = "#ffffff",
                            width = 250,
                            on_click = self.cadastrar,
                        )

        botao_voltar = ft.Button(content = "VOLTAR AO LOGIN", 
                            bgcolor = "#090036",
                            color = "#ffffff",
                            width = 250,
                            on_click = self.voltar_login,
                        )

        self.controls = [   
                            titulo, 
                            texto1, 
                            self.caixa_cadastrar_usuario,
                            self.caixa_cadastrar_senha,
                            botao_cadastrar,
                            botao_voltar]

    def cadastrar(self):
        if self.caixa_cadastrar_usuario.value == "" or self.caixa_cadastrar_senha.value == "":
            self.page.show_dialog(ft.SnackBar(ft.Text("Todos os campos devem ser preenchidos!", color="#ffffff"), bgcolor="#090036"))
            self.page.update()
        else:
            usuario = self.caixa_cadastrar_usuario.value
            senha = self.caixa_cadastrar_senha.value

            if Usuario().cadastrar(usuario, senha):
                self.page.show_dialog(ft.SnackBar(ft.Text("Seus dados foram registrados com sucesso!", color="#ffffff"), bgcolor="#160377"))
                self.page.update()               

            else:
                self.page.show_dialog(ft.SnackBar(ft.Text("Houve um problema ao registrar seus dados!", color="#ffffff"), bgcolor="#090036"))
                self.page.update()

    #funçao assincrona: permite que o programa continue executando outras tarefas em segundo plano enquanto espera a conclusão de uma operação demorada
    async def voltar_login(self):
        await self.pagina.push_route("/login") # await --> nao esperar
