from django.urls import path

from . import views


urlpatterns=[


path('',views.home,name="home"),


path('menu/',views.menu,name="menu"),


path('add-cart/',views.add_to_cart,name="add_to_cart"),


path('cart/',views.cart,name="cart"),


path('order/',views.order,name="order"),

path('qr/', views.qr_page, name='qr'),

path('confirm-order/', views.confirm_order, name='confirm_order'),

]