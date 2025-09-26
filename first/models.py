from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Tags(models.Model):
    name = models.CharField(max_length=50) 
    def __str__(self):
        # show the title on the admin panel
        return self.name


class posts (models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    tag = models.ManyToManyField(Tags)
    post_image = models.ImageField(upload_to='post_media/',default='post_media/1.png')
    published_date = models.DateTimeField(auto_now=True)

# str function is used to show the name of the objects instead of id
    def __str__(self):
        # show the title on the admin panel
        return self.title


class entryForm (models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    contact_number = models.CharField(max_length=10)
    password = models.CharField(max_length=100)    

    def __str__(self):
        return self.name
    

class comment(models.Model):
    comment = models.TextField() 
    post = models.ForeignKey(posts,on_delete=models.CASCADE)     
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True)

