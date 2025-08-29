from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobViewSet, CompanyViewSet

router = DefaultRouter()
router.register('jobs', JobViewSet, basename='jobs')
router.register('companies', CompanyViewSet, basename='companies')

urlpatterns = [ path('', include(router.urls)) ]
