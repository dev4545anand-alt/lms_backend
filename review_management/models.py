from django.db import models
from django.conf import settings
from course_management.models import Course
# Create your models here.


class Review(models.Model):

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    feedback = models.TextField()

    rating = models.IntegerField()

    class Meta:

        unique_together = ("student","course")

        
    