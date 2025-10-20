from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sneaker/<int:sneaker_id>/', views.sneaker_detail, name='sneaker_detail'),
    path('add_to_cart/<int:sneaker_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]