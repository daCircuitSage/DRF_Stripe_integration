from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('all_products/', product_list, name='product_list'),
    path('product/<int:pk>/', product_single, name='product'),
    path('checkout/<int:pk>/', create_checkout_session, name='checkout'),
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/refresh/', TokenRefreshView.as_view()),
]
