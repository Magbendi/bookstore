from django.db import models

# Create your models here.
class Author(models.Model):
    class Gender(models.TextChoices):
        MALE = "male", "Male"
        FEMALE = "female", "Female"
        OTHER = "other", "Other"
    name = models.CharField(max_length=200)
    gender = models.CharField(
        max_length=10,
        choices=Gender.choices,
        blank=True,
        null=True
        )
    born = models.DateField(blank=True, null=True)
    def __str__(self):
        return self.name
    




class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')
    genre = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveBigIntegerField(default=0)
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    

