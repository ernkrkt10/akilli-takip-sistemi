from django.urls import path
from core.views.appointment_views import (
    appointment_create,
    appointment_delete,
    appointment_list,
    appointment_update,
)
from core.views.auth_views import home_view, login_view, logout_view, register_view
from core.views.dashboard_views import dashboard_view
from core.views.history_views import history_view
from core.views.medication_views import (
    dose_record_create,
    medication_create,
    medication_delete,
    medication_list,
    medication_update,
)

urlpatterns = [
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('history/', history_view, name='history'),
    path('appointments/', appointment_list, name='appointment_list'),
    path('appointments/create/', appointment_create, name='appointment_create'),
    path('appointments/<int:pk>/edit/', appointment_update, name='appointment_update'),
    path('appointments/<int:pk>/delete/', appointment_delete, name='appointment_delete'),
    path('medications/', medication_list, name='medication_list'),
    path('medications/create/', medication_create, name='medication_create'),
    path('medications/<int:pk>/edit/', medication_update, name='medication_update'),
    path('medications/<int:pk>/delete/', medication_delete, name='medication_delete'),
    path('medications/<int:pk>/dose/', dose_record_create, name='dose_record_create'),
]