from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from core.forms import MedicationPlanForm
from core.models import DoseStatusRecord, MedicationPlan


@login_required
def medication_list(request):
    plans = MedicationPlan.objects.filter(owner=request.user).prefetch_related('dose_records').order_by('id')
    return render(request, 'medications/list.html', {'plans': plans})


@login_required
def medication_create(request):
    if request.method == 'POST':
        form = MedicationPlanForm(request.POST)
        if form.is_valid():
            plan = form.save(commit=False)
            plan.owner = request.user
            plan.save()
            messages.success(request, 'Medication plan created successfully.')
            return redirect('medication_list')
    else:
        form = MedicationPlanForm()

    return render(request, 'medications/form.html', {'form': form, 'action': 'Create'})


@login_required
def medication_update(request, pk):
    plan = get_object_or_404(MedicationPlan, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = MedicationPlanForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medication plan updated successfully.')
            return redirect('medication_list')
    else:
        form = MedicationPlanForm(instance=plan)

    return render(
        request,
        'medications/form.html',
        {'form': form, 'plan': plan, 'action': 'Update'},
    )


@login_required
def medication_delete(request, pk):
    plan = get_object_or_404(MedicationPlan, pk=pk, owner=request.user)
    if request.method == 'POST':
        plan.delete()
        messages.success(request, 'Medication plan deleted.')
        return redirect('medication_list')

    return render(request, 'medications/confirm_delete.html', {'plan': plan})


@login_required
def dose_record_create(request, pk):
    plan = get_object_or_404(MedicationPlan, pk=pk, owner=request.user)
    if request.method == 'POST':
        status = request.POST.get('status')
        valid_statuses = {choice[0] for choice in DoseStatusRecord.STATUS_CHOICES}
        if status in valid_statuses:
            DoseStatusRecord.objects.create(plan=plan, status=status)
            messages.success(request, f'Dose status recorded as "{status}".')
        else:
            messages.error(request, 'Invalid dose status selected.')
    return redirect('medication_list')