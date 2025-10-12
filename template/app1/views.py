from django.shortcuts import render

# Create your views here.
def money1(request):
    return render(request,"index.html")
def table(request):
    return render(request,'table.html')
def box(request):
    return render(request,'box.html')
def nav(request):
    return render(request,"nav.html")
def grid(request):
    return render(request,"grid.html")
