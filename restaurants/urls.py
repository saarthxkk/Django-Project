from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('ncr/order-food-online/', views.home, {'city_name': 'Delhi NCR', 'active_tab': 'delivery'}, name='ncr_order_online'),
    path('pure-veg/', views.home, {'veg_filter': 'Yes'}, name='pure_veg'),
    path('dining-out/', views.home, {'active_tab': 'dining'}, name='dining_out'),
    path('nightlife/', views.home, {'active_tab': 'nightlife'}, name='nightlife'),
    path('restaurant/<int:restaurant_id>/', views.restaurant_detail, name='restaurant_detail'),
    path('cuisine/<str:cuisine_name>/<str:veg_only>/', views.filter_by_cuisine_and_veg, name='filter_cuisine_veg'),
    re_path(r'^delivery/(?P<city_slug>[a-z-]+)/$', views.city_delivery, name='city_delivery'),
    path('add-restaurant/', views.add_restaurant, name='add_restaurant'),
    path('about/', views.AboutView.as_view(), name='about'),
]
