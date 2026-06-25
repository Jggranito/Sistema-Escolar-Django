from django import forms

from portal.models import Professor  # CORREÇÃO: caminho alterado para portal.models

# ERRO 4 ENCONTRADO: caminho passado de forma incorreta, em projeto djangos devemos passar o caminho completo a partir da raíz do projeto para importar módulos
# CORREÇÃO: caminho alterado para portal.models

class ProfessorForm(forms.ModelForm):
    class Meta:  # A classe meta serve para configurar o form
        model = Professor  # Define o model que o form representa
        fields = ['nome', 'sobrenome', 'email', 'telefone', 'registro',]
