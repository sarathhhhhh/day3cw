from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    job_title=models.CharField(max_length=100)
    salary=models.IntegerField()
    fulltime=models.BooleanField()

    def __str__(self):
        return self.name