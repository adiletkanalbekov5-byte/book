from django.db import models
from django.urls import reverse

class Author(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    def __str__(self):
        return self.name

class Genre(models.Model):
    name = models.CharField(max_length=80)
    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    year = models.PositiveIntegerField(null=True, blank=True)
    cover = models.ImageField(upload_to='covers/', null=True, blank=True)
    description = models.TextField()

    class Meta:
        ordering = ['title'] # <-- здесь ошибка


    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('book_detail', args=[str(self.id)])

