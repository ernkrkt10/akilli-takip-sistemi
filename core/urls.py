from django.http import HttpResponse
from django.urls import path
from core.views.auth_views import login_view, logout_view, register_view

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('appointments/', lambda request: HttpResponse('Appointments'), name='appointment_list'),
]