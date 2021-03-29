from rest_framework import routers
from django.urls import path, include

from .views import *

urlpatterns = [
    path('manage_zomato_employee/', ManageZomatoEmployeeViewSets.as_view()),
    path('manage_zomato_employee/<int:id>/', ManageZomatoEmployeeUpdateViewSets.as_view()),
    path('signin_zomato_employee/', ZomatoEmployeeSignup.as_view()),
    path('zomato_employee_profile/', ZomatoEmployeeProfile.as_view()),
    path('zomato_employee_notification/', ZomatoEmployeeNotificationViewsets.as_view()),
]
