from rest_framework import routers
from .views import *
from django.urls import path, include

router = routers.DefaultRouter()

urlpatterns = [
    path('signup_delivery_service/', Zomato_Delivery_Service_SignUP_View.as_view()),
]
