from django.urls import path
from drink.views import *
app_name="drink"

urlpatterns=[
    path('coca/',coca,name='coca'),
] 