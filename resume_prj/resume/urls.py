from django.urls import path
from .views import resume_view

urlpatterns = [
    path('resume1', resume_view),
]
