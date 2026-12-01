from datetime import date
from django.shortcuts import render, redirect
from django.views import View
from .models import Restaurant, MenuItem, Review


def home(request, **kwargs):
    search_query = request.GET.get('q', '').strip()
    cuisine_filter = request.GET.get('cuisine', '').strip()
    veg_filter = request.GET.get('veg', '').strip()
    min_rating = request.GET.get('rating', '').strip()
    max_cost = request.GET.get('max_cost', '').strip()
    max_time = request.GET.get('max_time', '').strip()
    sort_by = request.GET.get('sort', '').strip()
    active_tab = kwargs.get('active_tab', 'delivery')
    city_name = kwargs.get('city_name', 'Delhi NCR')

    if 'veg_filter' in kwargs and not veg_filter:
        veg_filter = kwargs['veg_filter']

    restaurants = Restaurant.objects.filter(city=city_name)

    if search_query:
        restaurants = restaurants.filter(name__icontains=search_query) | restaurants.filter(cuisines__icontains=search_query) | restaurants.filter(locality__icontains=search_query)
        restaurants = restaurants.filter(city=city_name)

    if cuisine_filter:
        restaurants = restaurants.filter(cuisines__icontains=cuisine_filter)

    if veg_filter == 'Yes':
        restaurants = restaurants.exclude(is_pure_veg='No')

    if min_rating:
        restaurants = restaurants.filter(rating__gte=min_rating)

    if max_cost == '300':
        restaurants = restaurants.filter(cost_for_two__lte=300)

    if max_time == '30':
        restaurants = restaurants.filter(delivery_time__lte=30)

    if sort_by == 'rating':
        restaurants = restaurants.order_by('-rating')
    elif sort_by == 'cost_low':
        restaurants = restaurants.order_by('cost_for_two')
    elif sort_by == 'time':
        restaurants = restaurants.order_by('delivery_time')
    else:
        restaurants = restaurants.order_by('-rating', 'delivery_time')

    inspiration_dishes = [
        {'name': 'Biryani', 'image': 'biryani.jpg'},
        {'name': 'Pizza', 'image': 'pizza.jpg'},
        {'name': 'Burger', 'image': 'burger.jpg'},
        {'name': 'North Indian', 'image': 'thali.jpg'},
        {'name': 'Momos', 'image': 'momos.jpg'},
        {'name': 'Chinese', 'image': 'chinese.jpg'},
        {'name': 'Rolls', 'image': 'rolls.jpg'},
        {'name': 'Cake', 'image': 'cake.jpg'},
    ]

    top_brands = Restaurant.objects.filter(is_top_brand='Yes').order_by('delivery_time')
    total_count = restaurants.count()
    first_restaurant = restaurants.first()
    last_restaurant = restaurants.last()
    brand_summary = Restaurant.objects.values('name', 'locality', 'rating')[:5]
    top_cuisines = ['North Indian', 'Biryani', 'Pizza', 'Burgers', 'Chinese', 'Momos']

    context = {
        'restaurants': restaurants,
        'inspiration_dishes': inspiration_dishes,
        'top_brands': top_brands,
        'total_count': total_count,
        'first_restaurant': first_restaurant,
        'last_restaurant': last_restaurant,
        'brand_summary': brand_summary,
        'top_cuisines': top_cuisines,
        'search_query': search_query,
        'cuisine_filter': cuisine_filter,
        'veg_filter': veg_filter,
        'min_rating': min_rating,
        'max_cost': max_cost,
        'max_time': max_time,
        'sort_by': sort_by,
        'active_tab': active_tab,
        'city_name': city_name,
    }
    return render(request, 'restaurants/home.html', context)


def filter_by_cuisine_and_veg(request, cuisine_name, veg_only):
    restaurants = Restaurant.objects.filter(cuisines__icontains=cuisine_name)
    if veg_only == 'veg':
        restaurants = restaurants.filter(is_pure_veg='Yes')
    restaurants = restaurants.order_by('-rating')

    context = {
        'restaurants': restaurants,
        'cuisine_name': cuisine_name,
        'veg_only': veg_only,
        'total_count': restaurants.count(),
        'city_name': 'Delhi NCR',
    }
    return render(request, 'restaurants/filtered_list.html', context)


def city_delivery(request, city_slug):
    city_label = city_slug.replace('-', ' ').title()
    if city_slug == 'ncr' or city_slug == 'delhi-ncr':
        city_label = 'Delhi NCR'
    restaurants = Restaurant.objects.filter(city=city_label).order_by('-rating')
    context = {
        'restaurants': restaurants,
        'cuisine_name': 'All Delivery',
        'veg_only': 'all',
        'total_count': restaurants.count(),
        'city_name': city_label,
    }
    return render(request, 'restaurants/filtered_list.html', context)


def restaurant_detail(request, restaurant_id):
    restaurant = Restaurant.objects.get(id=restaurant_id)
    menu_items = MenuItem.objects.filter(restaurant_id=restaurant_id).order_by('category', 'price')
    reviews = Review.objects.filter(restaurant_id=restaurant_id).order_by('-id')
    error_message = ''
    success_message = ''

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', '').strip()
        rating_value = request.POST.get('rating', '').strip()
        comment = request.POST.get('comment', '').strip()

        if not customer_name or not rating_value or not comment:
            error_message = 'Please fill in your name, rating, and review comment.'
        elif not rating_value.isdigit() or int(rating_value) < 1 or int(rating_value) > 5:
            error_message = 'Rating must be a number between 1 and 5.'
        else:
            Review.objects.create(
                restaurant_id=restaurant.id,
                customer_name=customer_name,
                rating=int(rating_value),
                comment=comment,
                review_date=date.today(),
            )
            success_message = 'Thank you! Your review has been added.'
            reviews = Review.objects.filter(restaurant_id=restaurant_id).order_by('-id')

    context = {
        'restaurant': restaurant,
        'menu_items': menu_items,
        'reviews': reviews,
        'menu_count': menu_items.count(),
        'review_count': reviews.count(),
        'error_message': error_message,
        'success_message': success_message,
    }
    return render(request, 'restaurants/restaurant_detail.html', context)


def add_restaurant(request):
    error_message = ''
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        cuisines = request.POST.get('cuisines', '').strip()
        locality = request.POST.get('locality', '').strip()
        city = request.POST.get('city', '').strip()
        rating = request.POST.get('rating', '').strip()
        cost_for_two = request.POST.get('cost_for_two', '').strip()
        delivery_time = request.POST.get('delivery_time', '').strip()
        offer_text = request.POST.get('offer_text', '').strip()
        is_pure_veg = request.POST.get('is_pure_veg', 'No').strip()
        image_name = request.POST.get('image_name', 'thali.jpg').strip()

        if not name or not cuisines or not locality or not cost_for_two or not delivery_time:
            error_message = 'Please fill in all required restaurant fields.'
        elif not cost_for_two.isdigit() or not delivery_time.isdigit():
            error_message = 'Cost for two and delivery time must be valid numbers.'
        else:
            new_restaurant = Restaurant.objects.create(
                name=name,
                cuisines=cuisines,
                locality=locality,
                city=city or 'Delhi NCR',
                rating=rating or '4.0',
                cost_for_two=int(cost_for_two),
                delivery_time=int(delivery_time),
                offer_text=offer_text or '20% OFF',
                is_pure_veg=is_pure_veg,
                is_top_brand='No',
                image_name=image_name,
                opened_date=date.today(),
            )
            return redirect('restaurant_detail', restaurant_id=new_restaurant.id)

    return render(request, 'restaurants/add_restaurant.html', {'error_message': error_message})


class AboutView(View):
    def get(self, request):
        total_restaurants = Restaurant.objects.count()
        total_dishes = MenuItem.objects.count()
        context = {
            'total_restaurants': total_restaurants,
            'total_dishes': total_dishes,
        }
        return render(request, 'restaurants/about.html', context)
