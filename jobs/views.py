from rest_framework import viewsets, permissions
from .models import Job, Company
from .serializers import JobSerializer, CompanySerializer

class JobViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Job.objects.select_related('company').order_by('-created_at')
    serializer_class = JobSerializer
    permission_classes = [permissions.AllowAny]

class CompanyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [permissions.AllowAny]

from rest_framework import filters
class JobViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Job.objects.select_related('company').order_by('-created_at')
    serializer_class = JobSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'location', 'skills']

