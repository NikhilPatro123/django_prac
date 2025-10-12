from django.shortcuts import render
from app.models import *

# Create your views here.
def display_country(request):
    QLCO=country.objects.all()
    d={'QLCO': QLCO}
    return render(request,'display_country.html',d)
def display_capital(request):
    QLCAO=capital.objects.all()
    d={'QLCAO': QLCAO}
    return render(request,'display_capital.html',d)