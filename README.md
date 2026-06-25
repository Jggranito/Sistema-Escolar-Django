# Sistema Escolar Django 🎓

## Descrição do Projeto
Este é um sistema escolar desenvolvido em Django para o gerenciamento de Professores, Alunos e Aulas. O projeto faz parte de um ciclo avaliativo da disciplina de Estrutura de Dados. O objetivo principal desta etapa foi atuar no *troubleshooting* da aplicação, identificando, comentando e corrigindo 8 erros intencionais espalhados pela arquitetura do projeto (Models, Views, Forms, Admin, URLs e Settings) para que o servidor funcione corretamente.

---

## 🛠️ Lista de Erros Encontrados e Corrigidos

**1. Erro de Importação (portal/models.py)**
* **Problema:** O campo `criacao_data` utilizava `timezone.now` como valor padrão, mas o módulo `timezone` não havia sido importado, gerando um `NameError`.
* **Correção:** Adicionada a importação `from django.utils import timezone` no início do arquivo.

**2. Tipo de Dado Incorreto (portal/models.py)**
* **Problema:** O campo `matricula` da classe `Aluno` estava declarado como `IntegerField`. Matrículas podem conter zeros à esquerda (ex: 0042), que seriam perdidos em um campo numérico inteiro.
* **Correção:** A declaração foi alterada para `models.CharField(max_length=10)`, preservando a formatação em texto.

**3. Caminho de Template Inválido (portal/views.py)**
* **Problema:** A view `index` tentava renderizar o template passando o caminho com o prefixo `templates/` (`'templates/portal/index.html'`). Como o `APP_DIRS: True` está ativado nas configurações, o Django já procura na pasta `templates` por padrão, causando um erro de `TemplateDoesNotExist`.
* **Correção:** O caminho foi ajustado para apontar diretamente para `'portal/index.html'`.

**4. Importação Relativa Inválida (portal/forms.py)**
* **Problema:** O módulo tentava importar a classe `Professor` usando `from models import Professor`. No Django, imports devem usar o caminho completo a partir da raiz, senão ocorre um `ModuleNotFoundError`.
* **Correção:** O import foi alterado para o caminho absoluto: `from portal.models import Professor`.

**5. Campo Inexistente no Admin (portal/admin.py)**
* **Problema:** O painel de administração tentava listar um campo chamado `'especialidade'` na classe `ProfessorAdmin`. Esse campo não existe no modelo atual, o que impedia a renderização do painel.
* **Correção:** O campo `'especialidade'` foi substituído por `'disciplina'` no `list_display`, que é o atributo correto correspondente no banco de dados.

**6. View Não Implementada (portal/urls.py e portal/views.py)**
* **Problema:** O arquivo de rotas do app apontava para `views.cadastro`, mas essa função não existia em `views.py`, gerando um `AttributeError`.
* **Correção:** Foi criada uma função `def cadastro(request):` em `views.py` que renderiza o template `portal/cadastro.html`, mantendo a rota funcional no arquivo `urls.py`.

**7. Sintaxe Inválida nas Rotas (sistema/urls.py)**
* **Problema:** Havia um erro de sintaxe (`SyntaxError`) na definição do `urlpatterns`, com texto livre inserido diretamente no meio do código Python, impedindo a inicialização do servidor.
* **Correção:** O texto inválido foi removido e a rota foi corrigida para incluir as rotas do app corretamente: `path('cadastro/', include('portal.urls'))`.

**8. App Não Registrado (sistema/settings.py)**
* **Problema:** O aplicativo principal `'portal'` não constava na lista `INSTALLED_APPS`. Sem isso, o Django ignora os models, templates e rotas do app.
* **Correção:** A string `'portal'` foi adicionada à lista `INSTALLED_APPS`.

---

## 🚀 Como rodar o projeto localmente

1. Certifique-se de ter o Python e o Django (versão 5.2) instalados na sua máquina.
2. Clone este repositório.
3. Pelo terminal, navegue até a pasta raiz do projeto (onde o arquivo `manage.py` está localizado).
4. Execute o comando para aplicar as migrações (caso necessário):
   ```bash
   python manage.py migrate
5. Inicie o servidor de desenvolvimento rodando o comando:
    ```Bash
    python manage.py runserver
6. Acesse no seu navegador o endereço padrão: http://127.0.0.1:8000/.

Aluno: João Gabriel de Oliveira Granito