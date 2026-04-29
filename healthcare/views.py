from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .models import Patient
from .models import Appointment, Doctor, Patient
from django.utils.dateparse import parse_datetime
from .models import Doctor

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # 👇 إنشاء Patient تلقائي
            Patient.objects.create(
                user=user,
                age=20  # مؤقتًا
            )

            login(request, user)
            return redirect('doctor_list')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})



def doctor_list(request):
    doctors = Doctor.objects.all()

    specialty = request.GET.get('specialty')

    if specialty:
        doctors = doctors.filter(specialty__icontains=specialty)

    return render(request, 'doctor_list.html', {'doctors': doctors})

def book_appointment(request):
    success = None
    error = None

    if request.method == "POST":
        doctor = Doctor.objects.get(id=request.POST.get("doctor"))
        patient = Patient.objects.get(id=request.POST.get("patient"))
        date = parse_datetime(request.POST.get("date"))

        appointment = Appointment(
            doctor=doctor,
            patient=patient,
            date=date
        )

        try:
            appointment.clean()
            appointment.save()
            success = "Appointment booked successfully!"
        except:
            error = "This time is already booked!"

    return render(request, 'book.html', {
        'doctors': Doctor.objects.all(),
        'patients': Patient.objects.all(),
        'success': success,
        'error': error
    })