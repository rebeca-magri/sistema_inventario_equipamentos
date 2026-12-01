import flet as ft
from src.model.usuario_model import Usuario

class LoginView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina
        self.route = "/login"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"


        titulo = ft.Text(value="Tela de Login",
                         size=30,
                         font_family = "CustomFont",)
        
        self.caixa_login = ft.TextField(label = "Login",
                                border_color = "#090036",
                                color = "#090036",
                                width=300,
                                ) 
        
        self.caixa_senha = ft.TextField(label = "Senha",
                                border_color = "#090036",
                                color = "#090036",
                                width = 300,
                                password = True,
                                can_reveal_password = True,
                                ) 
        
        botao_entrar = ft.Button(content = "ENTRAR", 
                          bgcolor = "#090036",
                          color = "#ffffff",
                          width = 250,
                          on_click = self.entrar
                        )
        
        botao_cadastre_se = ft.Button(content = "CADASTRE-SE", 
                          bgcolor = "#090036",
                          color = "#ffffff",
                          width = 250,
                          on_click = self.cadastrar_se
                        )
        
        self.controls = [titulo,
                         self.caixa_login,
                         self.caixa_senha,
                         botao_entrar,
                         botao_cadastre_se,
                        ]

    async def entrar(self):
        if self.caixa_login.value == "" or self.caixa_senha.value == "":
            self.page.show_dialog(ft.SnackBar(ft.Text("Todos os campos devem ser preenchidos!", color="#ffffff"), bgcolor="#090036"))
            self.page.update()
        
        else:
            login = self.caixa_login.value
            senha = self.caixa_senha.value

            resultado = Usuario().verificar(login, senha)

            if resultado:
                self.pagina.session.store.set("usuario_logado", resultado)
                self.nome_usuario = resultado.get("login")
                await self.verificando()
                self.page.show_dialog(ft.SnackBar(ft.Text(f"Seja bem-vindo(a) {self.nome_usuario}!", color="#ffffff"), bgcolor="#160377"))
                self.page.update()
            else:
                self.page.show_dialog(ft.SnackBar(ft.Text("Houve um problema no acesso!", color="#ffffff"), bgcolor="#090036"))
                self.page.update()

    async def cadastrar_se(self):   # se ele precisar cadastrar entra em Cadastro
        await self.pagina.push_route("/cadastro")

    async def verificando(self):    # ao verificar se o login e seha existem entra em Usuario
        await self.pagina.push_route("/usuario")
        