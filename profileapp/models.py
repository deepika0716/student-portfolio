from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    about = models.TextField()
    skills = models.TextField()
    photo = models.ImageField(upload_to="photos/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    college = models.CharField(max_length=200)
    department = models.CharField(max_length=100)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    project_title = models.CharField(max_length=200)

    project_description = models.TextField()

    project_link = models.URLField(blank=True)

    career_goal = models.TextField()

    location = models.CharField(max_length=150)
    project2_title = models.CharField(max_length=200, blank=True)
    project2_description = models.TextField(blank=True)
    project2_link = models.URLField(blank=True)

    project3_title = models.CharField(max_length=200, blank=True)
    project3_description = models.TextField(blank=True)
    project3_link = models.URLField(blank=True)
    def __str__(self):
        return self.name

# Create your models here.
