from django.db import models

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    excerpt = models.TextField()
    content = models.TextField()
    cover_image_url = models.URLField()
    published_date = models.DateField(auto_now_add=True)
    read_time_minutes = models.IntegerField(default=5)