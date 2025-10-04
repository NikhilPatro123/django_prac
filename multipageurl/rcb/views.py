from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse("kohili is captain")

# Create your views here.
