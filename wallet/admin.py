from django.contrib import admin
from .models import TravelWallet, GiftVoucher

@admin.register(TravelWallet)
class TravelWalletAdmin(admin.ModelAdmin):
    list_display = ('account_number', 'user', 'balance_kes', 'savings_goal_kes', 'target_trip_name')
    search_fields = ('account_number', 'user__username')

@admin.register(GiftVoucher)
class GiftVoucherAdmin(admin.ModelAdmin):
    list_display = ('code', 'recipient_name', 'amount_kes', 'created_at')
    search_fields = ('code', 'recipient_name')
    readonly_fields = ('created_at',)