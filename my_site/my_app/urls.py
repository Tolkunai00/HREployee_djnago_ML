from django.urls import path, include
from .views import HREmployeePredictAPIView


urlpatterns = [
    path('hreployee', HREmployeePredictAPIView.as_view(), name='hreployee')
]