from django.contrib import admin
from .models import Autor, Categoria, Posteo

admin.site.register(Autor)
admin.site.register(Categoria)
admin.site.register(Posteo)