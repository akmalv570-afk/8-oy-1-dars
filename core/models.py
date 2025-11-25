from django.db import models
from django.contrib.auth.models import User

class Quote(models.Model):
    text = models.TextField()
    author = models.CharField(max_length=100)
    created_by = models.ForeignKey(User,on_delete = models.CASCADE,related_name='quotes')
    created_at  = models.DateTimeField(auto_now_add=True,blank=True)


class DialyRandom(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    quote = models.ForeignKey(Quote,on_delete=models.CASCADE)
    date = models.DateField()


    class Meta:
        unique_together = ('user','date')
