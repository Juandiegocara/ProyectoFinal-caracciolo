from django import forms
from .models import Autor, Categoria, Posteo

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nombre', 'email', 'bio']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']

class PosteoForm(forms.ModelForm):
    class Meta:
        model = Posteo
        fields = ['titulo', 'contenido', 'autor', 'categoria']

class BusquedaForm(forms.Form):
    query = forms.CharField(label='Buscar por título', max_length=200)