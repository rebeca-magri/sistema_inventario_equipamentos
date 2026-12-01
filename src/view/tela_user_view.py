import flet as ft

class UsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.nome_usuario = dados_usuario.get("login", "")

        self.pagina = pagina
        self.route = "/usuario"
        self.bgcolor = "#fffdfd"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.controls = [
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(f"Bem-Vindo(a) {self.nome_usuario}", size=24, weight=ft.FontWeight.BOLD),
                ft.Image(src="img/user.png",
                            width=150,
                            height=150,),
                ft.Button(content = "Edit profile", #Só para decoração
                          bgcolor = "#090036",
                          color = "#ffffff",
                          width = 250,
                        )
            ],
        )
        ]