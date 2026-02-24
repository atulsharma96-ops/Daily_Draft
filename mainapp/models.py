from django.db import models

# Create your models here.
class LoginInfo(models.Model):
    usertype = models.CharField(max_length=50)
    username = models.CharField(max_length=200, unique=True)
    password = models.CharField(max_length=256)

class DailyDraft(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    author = models.CharField(max_length=200)
    cotent = models.TextField()
    image = models.ImageField(upload_to="draft_image/", null=True, blank=True)
    published_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
