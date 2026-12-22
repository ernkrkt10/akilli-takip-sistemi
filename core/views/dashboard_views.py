from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from core.models import Appointment, DoseStatusRecord, MedicationPlan


@login_required
def dashboard_view(request):
    today = timezone.localdate()

    upcoming_appointments = Appointment.objects.filter(
        owner=request.user,
        date__gte=today,
    ).order_by('date', 'time')

    medication_plans = (
        MedicationPlan.objects.filter(owner=request.user)
        .prefetch_related('dose_records')
        .order_by('id')
    )

    todays_doses = (
        DoseStatusRecord.objects.filter(
            plan__owner=request.user,
            recorded_at__date=today,
        )
        .select_related('plan')
        .order_by('-recorded_at')
    )

    context = {
        'today': today,
        'upcoming_appointments': upcoming_appointments,
        'medication_plans': medication_plans,
        'todays_doses': todays_doses,
    }
    return render(request, 'dashboard.html', context)