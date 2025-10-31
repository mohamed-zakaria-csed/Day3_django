from django.db import models
from tracks.models import Track_Unit
from datetime import date
from django.core.exceptions import ValidationError

class Trainee(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="Full Trainee Name")
    
    trainee_dob = models.DateField(verbose_name="Trainee Date of Birth") 
    
    trainee_photo = models.ImageField(upload_to='trainees_images/', null=True, blank=True, verbose_name="Trainee Photo")
    
    enrolled_tracks = models.ManyToManyField(Track_Unit, related_name='trainees_list', verbose_name="Enrolled Tracks") 
    
    def calculate_current_age(self):
        today = date.today()
        age = today.year - self.trainee_dob.year - ((today.month, today.day) < (self.trainee_dob.month, self.trainee_dob.day))
        return age

    def clean(self):
        if self.trainee_dob > date.today():
            raise ValidationError("Date of Birth cannot be in the future.")

    def __str__(self):
        return self.full_name