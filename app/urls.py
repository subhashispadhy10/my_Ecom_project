from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static
from django.views import View
urlpatterns = [
    path('', views.home,name='home'),
    path('product-detail/<int:pk>', views.product_detail, name='product-detail'),
    path('add-to-cart/', views.add_to_cart, name='add-to-cart'),
    path('show_cart/',views.show_cart,name='show_cart'),
    path('pluscart/',views.pluscart),
    path('minuscart/',views.minuscart),
    path('removecart/',views.removecart),
    path('payment-done/',views.payment_done,name='payment-done'),
    path('buy/', views.buy_now, name='buy-now'),
    path('profile/', views.profile, name='profile'),
    path('address/', views.address, name='address'),
    path('orders/', views.orders, name='orders'),
    path('changepassword/', views.change_password, name='changepassword'),
    path('mobile/', views.mobile, name='mobile'),
    path('mobile/<slug:data>', views.mobile, name='mobiledata'),
    path('login/', views.login_view, name='login'),
    path('registration/',views.CustomerRegistrationView.as_view(),name='customerregistration'),
    path('logout/',views.logout_view,name='logout'),
    
    path('checkout/', views.checkout, name='checkout'),
    path('fashion/',views.fashion,name='topwear'),
    path('bottomWear/',views.bottomfashion,name='bottomwear')
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
