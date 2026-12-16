from django.db import models
from django.conf import settings

class TravelWallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    account_number = models.CharField(max_length=20, default="KQF-8842")
    balance_kes = models.DecimalField(max_digits=10, decimal_places=2, default=25000.00)
    savings_goal_kes = models.DecimalField(max_digits=10, decimal_places=2, default=80000.00)
    target_trip_name = models.CharField(max_length=200, default="3-Day Maasai Mara Migration Safari")

class GiftVoucher(models.Model):
    code = models.CharField(max_length=20, unique=True)
    recipient_name = models.CharField(max_length=100)
    amount_kes = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)