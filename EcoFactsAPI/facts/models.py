from django.db import models

class Fact(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    year = models.IntegerField(default=2024)
    source = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.title
