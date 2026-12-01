from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('place/<int:restaurant_id>/<int:item_id>/', views.place_order, name='place_order'),
    path('success/<int:order_id>/', views.order_success, name='order_success'),
    path('cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
]
