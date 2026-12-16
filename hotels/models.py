from django.db import models

class Hotel(models.Model):
    REGION_CHOICES = [('COAST', 'Coast'), ('RIFT_VALLEY', 'Rift Valley'), ('CENTRAL', 'Central'), ('NAIROBI', 'Nairobi')]
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    region = models.CharField(max_length=20, choices=REGION_CHOICES)
    location_name = models.CharField(max_length=100)
    star_rating = models.IntegerField()
    resident_price_per_night_kes = models.DecimalField(max_digits=10, decimal_places=2)
    non_resident_price_per_night_usd = models.DecimalField(max_digits=10, decimal_places=2)
    cover_image_url = models.URLField()
    amenities = models.CharField(max_length=255, help_text="Comma-separated tags")
    is_featured = models.BooleanField(default=False)

    def __str__(self): return self.name