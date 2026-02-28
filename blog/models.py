from django.db import models
import datetime
import os

def getfile_path(requset, filename):
    now_time = datetime.datetime.now().strftime("%Y%m%d%H:%M:%S")
    new_filename = "%s%s" % (now_time, filename)
    return os.path.join('uploads/', new_filename)

class Destination(models.Model):
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.country
    
class BlogPost(models.Model):
    image = models.ImageField(upload_to='blog_images/')
    title = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    content = models.TextField(max_length=500)
    is_published = models.BooleanField(default=False)
    

    def __str__(self):
        return self.title


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='images/')
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class user(models.Model):
        username=models.CharField(max_length=150)
        email=models.EmailField(unique=True)
        password=models.CharField(max_length=128)


        def __str__(self):
            return self.username
