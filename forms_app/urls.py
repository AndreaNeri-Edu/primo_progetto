from django.urls import path
from .views import index, contatto

app_name="forms_app"
urlpatterns=[
    path('', index, name='index'),
    path('contattaci/', contatto, name='contatto'),
]