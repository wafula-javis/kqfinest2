import json
from django.core.management.base import BaseCommand
from django.db import transaction
from tours.models import Destination, TourPackage
from hotels.models import Hotel
from wallet.models import TravelWallet, GiftVoucher
from blog.models import BlogPost

class Command(BaseCommand):
    help = 'Seeds the database with rich, realistic placeholder data'

    @transaction.atomic
    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing existing data...')
        TourPackage.objects.all().delete()
        Destination.objects.all().delete()
        Hotel.objects.all().delete()
        BlogPost.objects.all().delete()

        self.stdout.write('Creating Destinations...')
        dests = {
            'mara': Destination.objects.create(name='Maasai Mara', slug='maasai-mara', region_category='KENYA', country='Kenya', tagline='The Ultimate Safari', description='World-renowned for the Great Migration.', cover_image_url='https://images.unsplash.com/photo-1516425098956-420e728fa1c2?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
            'amboseli': Destination.objects.create(name='Amboseli', slug='amboseli', region_category='KENYA', country='Kenya', tagline='Land of Giants', description='Famous for large elephant herds and views of Mount Kilimanjaro.', cover_image_url='https://images.unsplash.com/photo-1547471080-7cc2caa01a7e?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
            'diani': Destination.objects.create(name='Diani Beach', slug='diani-beach', region_category='KENYA', country='Kenya', tagline='Pristine Coastal Escape', description='White sands and turquoise waters of the Kenyan coast.', cover_image_url='https://images.unsplash.com/photo-1507525428034-8a912303b5f0?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
            'nairobi': Destination.objects.create(name='Nairobi', slug='nairobi', region_category='KENYA', country='Kenya', tagline='The Green City in the Sun', description='A vibrant hub blending urban energy with wildlife.', cover_image_url='https://images.unsplash.com/photo-1489746838009-8c46e118a3ee?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
            'naivasha': Destination.objects.create(name='Lake Naivasha', slug='lake-naivasha', region_category='KENYA', country='Kenya', tagline='Rift Valley Jewel', description='Freshwater lake surrounded by forests and wildlife.', cover_image_url='https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
            'zanzibar': Destination.objects.create(name='Zanzibar', slug='zanzibar', region_category='EAST_AFRICA', country='Tanzania', tagline='Spice Islands', description='Historic Stone Town and breathtaking beaches.', cover_image_url='https://images.unsplash.com/photo-1586861635167-e5223a6104f2?auto=format&fit=crop&w=800&q=80', is_top_destination=True),
        }

        self.stdout.write('Creating Tour Packages...')
        tours_data = [
            ('Nairobi National Park Half-Day Game Drive', 'nairobi-park-half-day', dests['nairobi'], 'DAY_TRIP', 'Nairobi', 1, 'Half Day', 8500, 85, 'https://images.unsplash.com/photo-1534177616072-ef7dc12044f9?auto=format&fit=crop&w=800&q=80', 'Morning game drive in the only national park within a capital city.', 'Transport, Park fees, Guide', 'Meals, Tips'),
            ('Hell’s Gate Gorge & Lake Naivasha Cycling', 'hells-gate-naivasha', dests['naivasha'], 'DAY_TRIP', 'Naivasha', 1, 'Full Day', 6500, 65, 'https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?auto=format&fit=crop&w=800&q=80', 'Cycle through wildlife and explore the dramatic gorge.', 'Bike hire, Park fees, Boat ride', 'Lunch, Tips'),
            ('Paragliding Adventure in Kerio Valley', 'kerio-paragliding', dests['naivasha'], 'DAY_TRIP', 'Rift Valley', 1, 'Full Day', 12000, 120, 'https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?auto=format&fit=crop&w=800&q=80', 'Soar above the breathtaking Rift Valley escarpment.', 'Flight, Transport, Certificate', 'Personal insurance'),
            ('3-Day Maasai Mara Migration Safari', '3-day-mara-safari', dests['mara'], 'SAFARI_STAY', 'Maasai Mara', 3, '3 Days / 2 Nights', 45000, 450, 'https://images.unsplash.com/photo-1547471080-7cc2caa01a7e?auto=format&fit=crop&w=800&q=80', 'Witness the great migration in luxury tented camps.', 'Transport, Park fees, 2 nights accommodation, All meals', 'Drinks, Tips, Personal items'),
            ('4-Day Amboseli & Tsavo Explorer', 'amboseli-tsavo', dests['amboseli'], 'SAFARI_STAY', 'Amboseli', 4, '4 Days / 3 Nights', 55000, 550, 'https://images.unsplash.com/photo-1551009175-15bdf9dcb580?auto=format&fit=crop&w=800&q=80', 'Kilimanjaro views and red elephants of Tsavo.', 'All transport, Park fees, Lodges, Meals', 'Flights, Travel insurance'),
            ('5-Day Diani Beach Coastal Escape', 'diani-coastal', dests['diani'], 'SAFARI_STAY', 'Diani', 5, '5 Days / 4 Nights', 60000, 600, 'https://images.unsplash.com/photo-1507525428034-8a912303b5f0?auto=format&fit=crop&w=800&q=80', 'Relax on pristine white sands with water sports.', 'Flights from Nairobi, 4 nights half-board, Transfers', 'Alcoholic drinks, Spa'),
            ('7-Day Kenya Classic Safari', 'kenya-classic', dests['nairobi'], 'SAFARI_STAY', 'Nairobi', 7, '7 Days / 6 Nights', 120000, 1200, 'https://images.unsplash.com/photo-1516425098956-420e728fa1c2?auto=format&fit=crop&w=800&q=80', 'The ultimate circuit: Mara, Nakuru, and Naivasha.', '4x4 Land Cruiser, All parks, Luxury lodges, Meals', 'International flights, Visas'),
            ('4-Day Zanzibar Spice & Beach Tour', 'zanzibar-spice', dests['zanzibar'], 'OUTBOUND', 'Zanzibar', 4, '4 Days / 3 Nights', 75000, 750, 'https://images.unsplash.com/photo-1586861635167-e5223a6104f2?auto=format&fit=crop&w=800&q=80', 'Explore Stone Town and relax on Nungwi Beach.', 'Flights, 3 nights accommodation, Spice tour', 'Zanzibar visa, Meals not specified'),
            ('5-Day Dubai City & Desert Safari', 'dubai-desert', dests['zanzibar'], 'OUTBOUND', 'Dubai', 5, '5 Days / 4 Nights', 150000, 1500, 'https://images.unsplash.com/photo-1512453964051-783fa9ed47c6?auto=format&fit=crop&w=800&q=80', 'Skyscrapers, shopping, and dune bashing.', 'Flights, 4 nights hotel, Desert safari, Transfers', 'Dubai visa, Personal shopping'),
            ('6-Day Cape Town & Winelands', 'cape-town-winelands', dests['zanzibar'], 'OUTBOUND', 'Cape Town', 6, '6 Days / 5 Nights', 180000, 1800, 'https://images.unsplash.com/photo-1580060839134-75c5f9c04883?auto=format&fit=crop&w=800&q=80', 'Table Mountain, Penguins, and Stellenbosch wines.', 'Flights, 5 nights accommodation, Wine tour', 'South Africa visa, Some meals'),
            ('4-Day Egypt Pyramids & Nile Cruise', 'egypt-nile', dests['zanzibar'], 'OUTBOUND', 'Egypt', 4, '4 Days / 3 Nights', 160000, 1600, 'https://images.unsplash.com/photo-1539650116574-8efeb43e2750?auto=format&fit=crop&w=800&q=80', 'Giza Pyramids and a relaxing Nile cruise.', 'Flights, 3 nights cruise/hotel, Guided tours', 'Egypt visa, Tips'),
            ('3-Day Lake Nakuru & Naivasha Weekend', 'nakuru-naivasha-weekend', dests['naivasha'], 'SAFARI_STAY', 'Lake Naivasha', 3, '3 Days / 2 Nights', 35000, 350, 'https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=800&q=80', 'Rhino sanctuary and boat rides among hippos.', 'Transport, Park fees, Lodge, Meals', 'Drinks, Optional activities'),
        ]
        for t in tours_data:
            TourPackage.objects.create(
                title=t[0], slug=t[1], destination=t[2], package_type=t[3], city_or_hub=t[4],
                duration_days=t[5], duration_label=t[6], resident_price_kes=t[7], non_resident_price_usd=t[8],
                cover_image_url=t[9], summary=t[10], inclusions=t[11], exclusions=t[12], is_featured=True,
                itinerary_json=json.dumps([{"day": 1, "title": "Arrival", "description": "Pick up and transfer to location."}, {"day": 2, "title": "Exploration", "description": "Full day guided activity."}, {"day": 3, "title": "Departure", "description": "Breakfast and return journey."}])
            )

        self.stdout.write('Creating Hotels...')
        hotels_data = [
            ('Swahili Beach Resort', 'swahili-beach', 'COAST', 'Diani', 5, 25000, 250, 'https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=800&q=80', 'Pool, Spa, Beach Access, WiFi'),
            ('Voyager Beach Resort', 'voyager-beach', 'COAST', 'Mombasa', 4, 18000, 180, 'https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=800&q=80', 'All Inclusive, Kids Club, Pool'),
            ('Peponi Hotel', 'peponi-hotel', 'COAST', 'Lamu', 4, 30000, 300, 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?auto=format&fit=crop&w=800&q=80', 'Boutique, Ocean View, Cultural Tours'),
            ('Lake Naivasha Sopa Resort', 'naivasha-sopa', 'RIFT_VALLEY', 'Naivasha', 4, 22000, 220, 'https://images.unsplash.com/photo-1564501049412-61c2a3083791?auto=format&fit=crop&w=800&q=80', 'Lake View, Wildlife, Conference'),
            ('Ole Sereni Hotel', 'ole-sereni', 'NAIROBI', 'Nairobi', 4, 15000, 150, 'https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=800&q=80', 'City View, Pool, Business Center'),
            ('Hemingways Nairobi', 'hemingways-nairobi', 'NAIROBI', 'Nairobi', 5, 45000, 450, 'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=800&q=80', 'Luxury, Butler Service, Gourmet Dining'),
            ('Sarova Woodlands', 'sarova-woodlands', 'RIFT_VALLEY', 'Naivasha', 4, 20000, 200, 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80', 'Forest Setting, Pool, Family Friendly'),
            ('Tribe Hotel', 'tribe-hotel', 'NAIROBI', 'Nairobi', 5, 35000, 350, 'https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?auto=format&fit=crop&w=800&q=80', 'Art-focused, Rooftop Bar, Gym'),
        ]
        for h in hotels_data:
            Hotel.objects.create(name=h[0], slug=h[1], region=h[2], location_name=h[3], star_rating=h[4], resident_price_per_night_kes=h[5], non_resident_price_per_night_usd=h[6], cover_image_url=h[7], amenities=h[8], is_featured=True)

        self.stdout.write('Creating Blog Posts...')
        BlogPost.objects.create(title='Mt. Ololokwe Hiking Guide', slug='mt-ololokwe-guide', excerpt='A comprehensive guide to conquering the sacred mountain.', content='Full content here...', cover_image_url='https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=800&q=80', read_time_minutes=6)
        BlogPost.objects.create(title='Best Time to Witness the Maasai Mara Great Migration', slug='mara-migration-time', excerpt='Plan your safari around the river crossings.', content='Full content here...', cover_image_url='https://images.unsplash.com/photo-1516425098956-420e728fa1c2?auto=format&fit=crop&w=800&q=80', read_time_minutes=5)
        BlogPost.objects.create(title='Top Rift Valley Weekend Escapes', slug='rift-valley-escapes', excerpt='Quick getaways from Nairobi to rejuvenate your soul.', content='Full content here...', cover_image_url='https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=800&q=80', read_time_minutes=4)

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with 6 destinations, 12 tours, 8 hotels, and 3 blog posts!'))