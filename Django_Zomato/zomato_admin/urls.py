from rest_framework import routers
from .views import *
from django.urls import path, include

router = routers.DefaultRouter()


urlpatterns = [
    path('manage_admin/', ManageAdminViewSets.as_view()),
    path('manage_admin/<int:id>/', ManageAdminUpdateViewSets.as_view()),
    path('create_admin/', CreateAdminViewSets.as_view()),
    path('admin_profile/', ZomatoAdminProfile.as_view()),
    path('admin_notification/', ZomatoAdminNotificationViewsets.as_view()),
    path('superuser_notification/', ZomatoSuperuserNotificationViewsets.as_view()),
    path('superuser_notification/<int:id>/', ZomatoSuperuserNotificationViewsets.as_view()),
]
