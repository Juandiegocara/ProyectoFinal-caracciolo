from django.shortcuts import render, redirect  # Herramientas para mostrar páginas y redirigir.
from django.contrib.auth.decorators import login_required  # Para requerir login en algunas vistas (requisito de tercera entrega).
from django.views.generic import ListView, DetailView  # Vistas genéricas para listas y detalles (simplifica código).
from .models import Posteo  # Importa modelo para usarlo.
from .forms import AutorForm, CategoriaForm, PosteoForm, BusquedaForm  # Importa los forms que creaste.

def inicio(request):  # Vista para la página principal (inicio).
    return render(request, 'blog/inicio.html')  # Muestra el template inicio.html (crearemos después).

@login_required  # Solo usuarios logueados pueden acceder (seguridad).
def crear_autor(request):  # Vista para crear autor.
    if request.method == 'POST':  # Si enviaron el form (clic en submit).
        form = AutorForm(request.POST)  # Carga los datos enviados.
        if form.is_valid():  # Si los datos son válidos (ej: email correcto).
            form.save()  # Guarda en la BD.
            return redirect('inicio')  # Redirige a inicio.
    else:  # Si es la primera vez (GET).
        form = AutorForm()  # Form vacío.
    return render(request, 'blog/crear_autor.html', {'form': form})  # Muestra template con el form.

@login_required
def crear_categoria(request):  # Similar para categoría.
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = CategoriaForm()
    return render(request, 'blog/crear_categoria.html', {'form': form})

@login_required
def crear_posteo(request):  # Para posteo.
    if request.method == 'POST':
        form = PosteoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = PosteoForm()
    return render(request, 'blog/crear_posteo.html', {'form': form})

def buscar_posteo(request):  # Vista para búsqueda (no requiere login).
    if request.method == 'POST':
        form = BusquedaForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data['query']  # Toma el texto buscado.
            resultados = Posteo.objects.filter(titulo__icontains=query)  # Busca títulos que contengan el texto (insensible a mayús).
            return render(request, 'blog/resultados_busqueda.html', {'resultados': resultados, 'query': query})
    else:
        form = BusquedaForm()
    return render(request, 'blog/buscar_posteo.html', {'form': form})

class PosteoListView(ListView):  # Vista genérica para lista de posteos (muestra todos).
    model = Posteo  # Usa el modelo Posteo.
    template_name = 'blog/lista_posteos.html'  # Template a usar (crearemos).
    context_object_name = 'posteos'  # Nombre de la variable en el template.

class PosteoDetailView(DetailView):  # Vista para detalle de un posteo específico.
    model = Posteo
    template_name = 'blog/detalle_posteo.html'  