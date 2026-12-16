from django.contrib import admin
from .models import CustomQuoteRequest

@admin.register(CustomQuoteRequest)
class CustomQuoteRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'destination_interest', 'travel_dates', 'guests', 'submitted_at')
    list_filter = ('destination_interest', 'submitted_at')
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('submitted_at',)