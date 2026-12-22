from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from core.models import Appointment, DoseStatusRecord


@login_required
def history_view(request):
    today = timezone.localdate()

    past_appointments = Appointment.objects.filter(
        owner=request.user,
        date__lt=today,
    ).order_by('-date', '-time')

    dose_history = (
        DoseStatusRecord.objects.filter(plan__owner=request.user)
        .select_related('plan')
        .order_by('-recorded_at')
    )

    context = {
        'today': today,
        'past_appointments': past_appointments,
        'dose_history': dose_history,
    }
    return render(request, 'history.html', context)