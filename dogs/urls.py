from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('perros/', views.obtener_perros, name='obtener_perros'),
    path('perros/<int:id>/', views.obtener_perro_por_id, name='obtener_perro_por_id'),
    path('perros/raza/<str:raza>/', views.obtener_por_raza, name='obtener_por_raza'),
    path('perros/buscar/<str:nombre>/', views.buscar_perros, name='buscar_perros'),
    path('perros/filtrar/', views.filtrar_perros, name='filtrar_perros'),
    path('perros/adoptables/', views.perros_adoptables, name='perros_adoptables'),
]