from rest_framework import routers
from django.urls import path, include

from .views import *

urlpatterns = [
    path('manage_zomato_restaurant/', ManageRestaurantEmployeeViewSets.as_view()),
    path('manage_zomato_restaurant/<int:id>/', ManageRestaurantEmployeeViewSets.as_view()),
    path('signin_zomato_restaurant/', ZomatoRestaurantSignupViewsets.as_view()),
    path('zomato_restaurant_profile/', ZomatoRestaurantProfileViewsets.as_view()),
    path('zomato_restaurant_notification/', ZomatoRestaurantNotificationViewsets.as_view()),
]
