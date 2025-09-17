from rest_framework import routers

from .models import Student
from .views import userviewSet

# SIMPLE ROUTER

# router = routers.SimpleRouter()
# router.register(r'Student', userviewSet)

# urlpatterns = router.urls


# DEFAULT ROUTER
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'users',  userviewSet, basename='Student')
urlpatterns = router.urls