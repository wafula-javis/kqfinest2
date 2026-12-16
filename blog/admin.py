from django.contrib import admin
from .models import BlogPost

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_date', 'read_time_minutes')
    list_filter = ('published_date',)
    search_fields = ('title', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}