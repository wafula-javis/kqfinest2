from django.contrib import admin
from .models import Hotel

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'location_name', 'region', 'star_rating', 'resident_price_per_night_kes', 'is_featured')
    list_filter = ('region', 'star_rating', 'is_featured')
    search_fields = ('name', 'location_name')
    prepopulated_fields = {'slug': ('name',)}