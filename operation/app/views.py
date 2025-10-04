from django.shortcuts import render

# Create your views here.
d={'a':20,'b':30}
n={'name':"Nikhil",'location':'bhanjanagar'}
def ifelseop(request):
    return render(request,'ifelseop.html',d)
def forop(request):
    return render(request,'forop.html',n)