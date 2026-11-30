from django.urls import path
from .views import index, contatto, lista_contatti

app_name="forms_app"
urlpatterns=[
    path('', index, name='index'),
    path('contattaci/', contatto, name='contatto'),
    path('lista_contatti/', lista_contatti, name='lista_contatti'),
]