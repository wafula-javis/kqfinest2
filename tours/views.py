from django.shortcuts import render
from tours.models import TourPackage, Destination
from hotels.models import Hotel
from blog.models import BlogPost
from .models import CustomQuoteRequest
from django.http import JsonResponse

def home(request):
    context = {
        'featured_tours': TourPackage.objects.filter(is_featured=True)[:4],
        'destinations': Destination.objects.filter(is_top_destination=True)[:6],
        'featured_hotels': Hotel.objects.filter(is_featured=True)[:4],
        'blog_posts': BlogPost.objects.all()[:3],
    }
    return render(request, 'home.html', context)

def submit_quote(request):
    if request.method == 'POST':
        CustomQuoteRequest.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            destination_interest=request.POST.get('destination_interest'),
            travel_dates=request.POST.get('travel_dates'),
            guests=request.POST.get('guests'),
            budget_range=request.POST.get('budget_range'),
            notes=request.POST.get('notes')
        )
        return JsonResponse({'status': 'success', 'message': 'Quote request submitted successfully!'})
    return JsonResponse({'status': 'error'}, status=400)