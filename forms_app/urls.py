from django.urls import path
from .views import index, contatti

app_name="forms_app"
urlpatterns=[
    path('', index, name='index'),
    path('contatti/', contatti, name='contatti'),
]