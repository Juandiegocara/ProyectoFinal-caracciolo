from django.urls import path  
from . import views 

urlpatterns = [
    path('', views.inicio, name='inicio'), 
    path('crear_autor/', views.crear_autor, name='crear_autor'),  
    path('crear_categoria/', views.crear_categoria, name='crear_categoria'),  
    path('crear_posteo/', views.crear_posteo, name='crear_posteo'),
    path('buscar_posteo/', views.buscar_posteo, name='buscar_posteo'),
    path('posteos/', views.PosteoListView.as_view(), name='lista_posteos'), 
    path('posteos/<int:pk>/', views.PosteoDetailView.as_view(), name='detalle_posteo'), 
]