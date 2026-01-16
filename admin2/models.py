from django.db import models

class Kitob(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.CharField(max_length=150)
    nashr_yili = models.IntegerField()
    sahifa_soni = models.IntegerField()

    def __str__(self):
        return f"{self.nomi} - {self.muallif}"
