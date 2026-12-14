from django.urls import path
from core.views.appointment_views import (
    appointment_create,
    appointment_delete,
    appointment_list,
    appointment_update,
)
from core.views.auth_views import login_view, logout_view, register_view

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('appointments/', appointment_list, name='appointment_list'),
    path('appointments/create/', appointment_create, name='appointment_create'),
    path('appointments/<int:pk>/edit/', appointment_update, name='appointment_update'),
    path('appointments/<int:pk>/delete/', appointment_delete, name='appointment_delete'),
]