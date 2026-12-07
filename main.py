import flet as ft
from src.view.cadastro_user_view import CadastroUsuarioView
from src.view.login_user_view import LoginView
from src.view.tela_user_view import UsuarioView
from src.view.adicionar_equipamento_view import AdicionarEquipamentoView
from src.view.equipamentos_view import EquipamentosView
from src.view.alocacao_view import AlocacaoEquipamentosView

def main (pagina:ft.Page):

    def set_screen(index: int): 
        rotas = { 
            0: "/usuario",
            1: "/adicionar_equipamento",
            2: "/todos_equipamentos",
            3: "/alocacao",
            4: "/login"
        }
        rota_escolhida = rotas.get(index) # Busca no dicionário a rota ao numero clicado
        if rota_escolhida:
            pagina.navigate(rotas[index]) # Navega para a rota escolhida

    def construir_barra_de_navegacao(screen_index: int) -> ft.NavigationBar: # Função que cria a barra de menu
        dados_usuario = pagina.session.store.get("usuario_logado") or {} # Busca os dados do usuário salvos na sessão (ou retorna vazio se não houver) # Quando a pessoa faz login, você salva o usuário na sessão. É daí que a tela de categorias sabe quem está usando o programa naquele momento
        nome_usuario = dados_usuario.get("login", "") #Pega o nome da pessoa colocado em login

        DESTINATIONS = [  
            (f"{nome_usuario}", ft.Icons.PERSON_OUTLINED, ft.Icons.PERSON),
            ("Cadastrar Equipamentos", ft.Icons.CATEGORY_OUTLINED, ft.Icons.CATEGORY),
            ("Todos os Equipamentos", ft.Icons.RECEIPT_LONG_OUTLINED, ft.Icons.RECEIPT_LONG),  
            ("Alocação", ft.Icons.ASSIGNMENT_IND_OUTLINED, ft.Icons.ASSIGNMENT_IND),
            ("Sair", ft.Icons.LOGOUT_OUTLINED, ft.Icons.LOGOUT),
        ]

        def MudancaNav(e: ft.Event[ft.NavigationBar]): # Função que diz quando o usuário clica em algum item da barra
            set_screen(e.control.selected_index) # Pega o número da aba clicada e chama a função que troca de tela

        return ft.NavigationBar(  # Componente visual da barra
                selected_index=screen_index, # Define o ícone ativo ao clicar
                on_change=MudancaNav, # Ao clicar, mude a tela
                destinations=[  # Inicia a criação da lista de botões visuais
                    ft.NavigationBarDestination( # Cria cada botão individual
                        label=label,
                        icon=icon,
                        selected_icon=selected_icon, # Define o ícone que aparece quando a aba está selecionada
                    )
                    for label, icon, selected_icon in DESTINATIONS # Repete a criação acima para cada item da lista (for)
                ],
            )  
      
    def roteamento(e=None):  # Função responsável por trocar o conteúdo visual da tela sempre que a rota mudar
        pagina.views.clear() # Limpa todas as telas anteriores

        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina) # Cria a tela de cadastro de usuário
            pagina.views.append(tela_cadastro_usuario) # Adiciona a tela de cadastro na página para ser exibida
        
        elif pagina.route == "/login":
            tela_login_usuario = LoginView(pagina)
            pagina.views.append(tela_login_usuario)

        elif pagina.route == "/usuario":
            tela = UsuarioView(pagina)
            tela.navigation_bar = construir_barra_de_navegacao(0) # Anexa a barra de navegação nessa tela, marcando o botão 0 como ativo
            pagina.views.append(tela)

        elif pagina.route == "/adicionar_equipamento":
            tela = AdicionarEquipamentoView(pagina)
            tela.navigation_bar = construir_barra_de_navegacao(1) # Anexa a barra de navegação nessa tela, marcando o botão 1 como ativo
            pagina.views.append(tela)

        elif pagina.route == "/todos_equipamentos":
            tela = EquipamentosView(pagina)
            tela.navigation_bar = construir_barra_de_navegacao(2) # Anexa a barra de navegação nessa tela, marcando o botão 2 como ativo
            pagina.views.append(tela)

        elif pagina.route == "/alocacao":
            tela = AlocacaoEquipamentosView(pagina)
            tela.navigation_bar = construir_barra_de_navegacao(3) # Anexa a barra de navegação nessa tela, marcando o botão 3 como ativo
            pagina.views.append(tela)
              
        pagina.update()

    pagina.on_route_change = roteamento #quando alguem quiser mudar a pagina chama o roteamento
    roteamento()

    pagina.navigate("/login")

ft.run(main)