from django.shortcuts import render
from .forms import FormContatto

# Create your views here.
def index(request):
    return render(request, "forms_app/index.html")

def contatti(request):
    form = FormContatto()
    context = {"form": form}
    return render(request, "forms_app/contatto.html", context)