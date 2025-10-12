from django.db import models

# Create your models here.

class country(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name
class capital(models.Model):
    capital_id=models.IntegerField(primary_key=True)
    name=models.CharField()
    country_id=models.OneToOneField(country,on_delete=models.CASCADE)
    def __str__(self):
        return self.name
