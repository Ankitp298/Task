from django.db import models
from django.forms import ValidationError
from django.conf import settings

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(settings.AUTH_USER_MODEL,
                                on_delete=models.CASCADE,
                                related_name="blogs",
                                null=True,
                                blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='blog/',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title