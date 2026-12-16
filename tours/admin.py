from django.contrib import admin
from .models import Destination, TourPackage

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'region_category', 'is_top_destination')
    list_filter = ('region_category', 'is_top_destination')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'package_type', 'resident_price_kes', 'non_resident_price_usd', 'is_featured')
    list_filter = ('package_type', 'destination', 'is_featured')
    prepopulated_fields = {'slug': ('title',)}