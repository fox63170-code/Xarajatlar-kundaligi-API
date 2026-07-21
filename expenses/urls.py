from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, ExpenseViewSet, SummaryView

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'expenses', ExpenseViewSet, basename='expense')

urlpatterns = [
    path('summary/', SummaryView.as_view(), name='summary'),
] + router.urls
 