from django.urls import path

from portal import views

# ERRO 6 ENCONTRADO: cadastro não existia em views.py
# CORREÇÃO: foi criada a view cadastro em views.py

# exemplo: path('index/', views.index)
urlpatterns = [
    path('index/', views.index),
    path('cadastro/', views.cadastro),  # CORREÇÃO: foi criada a view cadastro em views.py
]


# Verbos HTTP - FRONTEND <-> BACKEND
#  GET -> www.escola.com -> Exiba a página home da escola.
#  POST -> www.escola.com/cadastro -> Cadastrando um novo usuário.
#  PUT -> www.escola.com/logado/alterar/1 -> Alterando o dado do usuário.
#  DELETE -> www.escola.com/logado/deletar/1 -> Deletando um usuário.
