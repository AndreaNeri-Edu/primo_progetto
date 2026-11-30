from django.http import HttpResponse
from django.shortcuts import render
from .forms import FormContatto
from .models import Contatto

# Create your views here.
def index(request):
    return render(request, "forms_app/index.html")

def contatto(request):
    if request.method == "POST":
        form = FormContatto(request.POST)
        if form.is_valid():
            print("Il Form è Valido!")
            print("NOME: ", form.cleaned_data["nome"])
            print("COGNOME: ", form.cleaned_data["cognome"])
            print("EMAIL: ", form.cleaned_data["email"])
            print("CONTENUTO: ", form.cleaned_data["contenuto"])
            print("Salvo il contatto nel database")
            nuovo_contatto = form.save()
            print("Contatto Salvato: ", nuovo_contatto)
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)
            return HttpResponse("<h1>Grazie per averci contattato!</h1>")

    else:
        form = FormContatto()

    context = {"form": form}
    return render(request, "forms_app/contatto.html", context)

def lista_contatti(request, contatto_id=None):
    if contatto_id is None:
        contatti = Contatto.objects.all()
    else:
        contatti = Contatto.objects.filter(id=contatto_id)
    context = {
        'contatti': contatti,
        'filtrata_per_contatto': contatto_id is not None,
    }
    return render(request, "forms_app/lista_contatti.html", context)