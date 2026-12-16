from django.db import models

class Destination(models.Model):
    REGION_CHOICES = [('KENYA', 'Kenya'), ('EAST_AFRICA', 'East Africa'), ('INTERNATIONAL', 'International')]
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    region_category = models.CharField(max_length=20, choices=REGION_CHOICES)
    country = models.CharField(max_length=50)
    tagline = models.CharField(max_length=150)
    description = models.TextField()
    cover_image_url = models.URLField()
    is_top_destination = models.BooleanField(default=False)

    def __str__(self): return self.name

class TourPackage(models.Model):
    TYPE_CHOICES = [('DAY_TRIP', 'Day Trip'), ('SAFARI_STAY', 'Safari Stay'), ('OUTBOUND', 'Outbound')]
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='tours')
    package_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    city_or_hub = models.CharField(max_length=100)
    duration_days = models.IntegerField()
    duration_label = models.CharField(max_length=50)
    resident_price_kes = models.DecimalField(max_digits=10, decimal_places=2)
    non_resident_price_usd = models.DecimalField(max_digits=10, decimal_places=2)
    cover_image_url = models.URLField()
    summary = models.TextField()
    itinerary_json = models.JSONField(default=list)
    inclusions = models.TextField()
    exclusions = models.TextField()
    is_featured = models.BooleanField(default=False)

    def __str__(self): return self.title