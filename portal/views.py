from django.shortcuts import render

# ERRO 3 ENCONTRADO: caminho passado de forma incorreta com templates/, o djago já procura automaticamente na pasta templates
# CORREÇÃO: caminho alterado para portal/index.html

# GET, POST, PUT, DELETE
# REQUEST <-> RESPONSE
# RENDER -> RENDERIZAR

# CRIANDO UMA VIEW PARA APRESENTAR A PÁGINA INDEX - USE FUNÇÃO
def index(request):  # É a request feita pelo usuário
    return render(
        request,
        'portal/index.html' # CORREÇÃO: caminho alterado para portal/index.html
    )


# FUNÇÃO DE CADASTRO ADICIONADA (APENAS PARA FUNCIONAR)
def cadastro(request):
    return render(
        request,
        'portal/cadastro.html'
    )