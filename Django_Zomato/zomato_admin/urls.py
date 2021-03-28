from rest_framework import routers
from .views import *
from django.urls import path, include

router = routers.DefaultRouter()
router.register("manage_admin", ManageAdminViewSets, "manage_admin")

urlpatterns = [
    path(r'', include(router.urls)),
]
