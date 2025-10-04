from django.shortcuts import render

# Create your views here.
def lays(request):
    return render(request,'lays.html')