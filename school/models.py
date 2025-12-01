from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    duration = models.PositiveIntegerField(default=0, blank=True, null=True)

    def __str__(self):
        return self.title

class Trainer(models.Model):
    name = models.CharField(max_length=20)
    bio = models.TextField(blank=True, null=True)
    experience = models.PositiveIntegerField(default=0, blank=True, null=True)

    def __str__(self):
        return self.name

class Announcement(models.Model):
    title = models.CharField(max_length=50)
    message = models.TextField(blank=True, null=True)
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title