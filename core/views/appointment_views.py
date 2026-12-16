from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from core.forms import AppointmentForm
from core.models import Appointment


@login_required
def appointment_list(request):
    appointments = Appointment.objects.filter(owner=request.user).order_by('date', 'time')
    return render(request, 'appointments/list.html', {'appointments': appointments})


@login_required
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.owner = request.user
            appointment.save()
            messages.success(request, 'Appointment created successfully.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm()

    return render(request, 'appointments/form.html', {'form': form, 'action': 'Create'})


@login_required
def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment updated successfully.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm(instance=appointment)

    return render(
        request,
        'appointments/form.html',
        {'form': form, 'appointment': appointment, 'action': 'Update'},
    )


@login_required
def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, owner=request.user)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Appointment deleted.')
        return redirect('appointment_list')

    return render(request, 'appointments/confirm_delete.html', {'appointment': appointment})