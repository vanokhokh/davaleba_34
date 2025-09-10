from django.db import models

class Person(models.Model):
    title = models.CharField(max_length=20)

    class Meta:
        db_table = 'person'
        verbose_name_plural = 'person'

    def __str__(self):
        return self.title