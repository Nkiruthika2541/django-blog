from django.db import models

# Create your models here.
class Writer(models.Model):
  name = models.CharField(max_length=100)
  
  def __str__(self):
    return self.name
    
class Category(models.Model):
  categories = models.CharField(max_length=100)
  
  def __str__(self) :
    return self.categories

class Content(models.Model):
  author = models.ForeignKey(Writer, on_delete = models.CASCADE)
  category = models.ForeignKey(Category, on_delete = models.CASCADE,default = '')
  topic = models.CharField(max_length=500)
  content = models.TextField()
  published_date = models.DateTimeField()
  
  def __str__(self):
    return self.topic