from django.db import models

class Track_Unit(models.Model):
    unit_title = models.CharField(max_length=150) 

    class Meta:
        verbose_name = "Training Unit"
        verbose_name_plural = "Training Units"

    def __str__(self):
        return self.unit_title