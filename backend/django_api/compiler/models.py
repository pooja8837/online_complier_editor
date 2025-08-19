from django.db import models
from django.contrib.auth.models import User 


# Create your models here.

class CodeSnippet(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.TextField()
    language = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add = True)


