
from django.db import models

class Ct(models.Model):
    query = models.CharField(max_length=100, unique=True)
    count = models.PositiveIntegerField(default=1)

    def _str_(self):
        return f"{self.query} - {self.count}"