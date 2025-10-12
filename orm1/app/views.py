from django.shortcuts import render
from app.models import *
from django.db.models.functions import Length

# Create your views here.


def display_topics(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    return render(request,'display_topics.html',d)
def display_webpages(request):

    QLWO=Webpage.objects.filter(topic_name="cricket")
    # QLWO=Webpage.objects.all()
    QLWO=Webpage.objects.all()[::-1]
    QLWO=Webpage.objects.all().order_by('name')
    QLWO=Webpage.objects.all().order_by('name')[::-1]
    QLWO=Webpage.objects.all().order_by('-name')
    QLWO=Webpage.objects.all().order_by(Length('name'))
    QLWO=Webpage.objects.all().order_by(Length('name').desc())
    QLWO=Webpage.objects.filter(id__in=(2,1,5))
    QLWO=Webpage.objects.filter(id__range=(2,5))   
    QLWO=Webpage.objects.filter(id__gte=2)
    QLWO=Webpage.objects.filter(id__lte=2) 
    QLWO=Webpage.objects.filter(name__startswith='v')
    QLWO=Webpage.objects.filter(name__endswith='t')
    QLWO=Webpage.objects.filter(name__contains='t')
    QLWO=Webpage.objects.filter(name__regex='^v\w*')
    QLWO=Webpage.objects.filter(name__isnull=False)




   





    d={'QLWO':QLWO}
    return render(request,'display_webpages.html',d)
def display_authors(request):
    QLAO=AccessRecord.objects.all()
    QLAO=AccessRecord.objects.filter(date='2025-10-10')
    # QLAO=AccessRecord.objects.all()


    d={'QLAO':QLAO}
    return render(request,'display_authors.html',d)