from django.urls import path
from snacks.views import *
app_name="snacks"

urlpatterns=[
    path('lays/',lays,name='lays'),
]