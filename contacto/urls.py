from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='contacto'),
    path('añadir/',views.añadir, name='añadir'),
    path('ver/<int:id>', views.ver, name='ver'),
    path('editar/<int:id>', views.editar, name='editar'),
    path('borrar/<int:id>', views.borrar, name='borrar')
]