from django.contrib import admin
from django.urls import include, path

# ERRO 7 ENCONTRADO: sintax inválida para o caminho da rota de cadastro
# CORREÇÃO: caminho corrigido

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cadastro/', include('portal.urls')),  # CORREÇÃO: caminho corrigido
]


# Verbos HTTP - FRONTEND <-> BACKEND
#  GET -> www.escola.com -> Exiba a página home da escola.
#  POST -> www.escola.com/cadastro -> Cadastrando um novo usuário.
#  PUT -> www.escola.com/logado/alterar/1 -> Alterando o dado do usuário.
#  DELETE -> www.escola.com/logado/deletar/1 -> Deletando um usuário.
