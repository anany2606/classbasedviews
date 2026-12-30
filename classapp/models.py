from django.db import models

# Create your models here.
class Company(models.Model):
    Name = models.CharField(max_length=50)
    CEO = models.CharField(max_length=50)
    Origin = models.CharField(max_length=50)
    Est_Year = models.CharField(max_length=4)
    
    def __str__(self):
        return self.Name

class Product(models.Model):
    Name = models.CharField(max_length=50)
    Color = models.CharField(max_length=40)
    Price = models.PositiveIntegerField()
    Man_date = models.DateField()

    company = models.ForeignKey(Company,related_name='companies',on_delete=models.CASCADE)
