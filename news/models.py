from django.db import models
from django.contrib.auth.models import User

class BasePost(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        abstract = True
        ordering = ['-created_at']

class News(BasePost):
    pass

class Article(BasePost):
    pass
