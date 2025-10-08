from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_overview),
    path('facts/', views.get_facts),
    path('facts/<int:pk>/', views.get_fact),
]
