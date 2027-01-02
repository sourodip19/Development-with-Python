from django.urls import path
from . import views

urlpatterns = [
    path('leave/', views.leave_application, name='leave_application'),
]