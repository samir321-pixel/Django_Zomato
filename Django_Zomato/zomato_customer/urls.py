from rest_framework import routers
from django.urls import path, include

from .views import *

urlpatterns = [
    path('manage_zomato_customer/', ManageCustomerViewSets.as_view()),
    path('signin_zomato_customer/', ZomatoCustomerSignup.as_view()),
    path('zomato_customer_profile/', ZomatoCustomerProfile.as_view()),
    path('zomato_customer_notification/', ZomatoCustomerNotificationViewsets.as_view()),
]
