from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Blog(models.Model):
    title = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='blogs')
    image = models.ImageField(upload_to='blog_images/', null=True, blank=True)
    def __str__(self):
        return self.title
