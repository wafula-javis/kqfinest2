from django.db import models

class CustomQuoteRequest(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    destination_interest = models.CharField(max_length=100)
    travel_dates = models.CharField(max_length=50)
    guests = models.IntegerField()
    budget_range = models.CharField(max_length=50)
    notes = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)