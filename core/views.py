from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Doctor, Patient, Appointment, Disease, Staff
from .forms import DoctorForm, PatientForm, AppointmentForm, DiseaseForm, StaffForm

@login_required(login_url='login')
def home(request):
    from .models import Doctor, Patient, Appointment, Staff

    context = {
        'total_doctors': Doctor.objects.count(),
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_staff': Staff.objects.count(),
    }

    return render(request, 'home.html', context)


def add_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')
    else:
        form = DoctorForm()

    return render(request, 'add_doctor.html', {'form': form})


def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {
        'doctors': doctors
    })


def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {
        'patients': patients
    })


def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'add_patient.html', {'form': form})


def edit_patient(request, id):
    patient = Patient.objects.get(id=id)

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'edit_patient.html', {
        'form': form, 'patient': patient
    })


def delete_patient(request, id):
    patient = Patient.objects.get(id=id)

    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')

    return render(request, 'delete_patient.html', {
        'patient': patient
    })


def edit_doctor(request, id):
    doctor = Doctor.objects.get(id=id)

    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')
    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'edit_doctor.html', {
        'form': form,
        'doctor': doctor
    })

def delete_doctor(request, id):
    doctor = Doctor.objects.get(id=id)

    if request.method == 'POST':
        doctor.delete()
        return redirect('doctor_list')

    return render(request, 'delete_doctor.html', {
        'doctor': doctor
    })

def add_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()

    return render(request, 'add_appointment.html', {
        'form': form
    })

def appointment_list(request):
    appointments = Appointment.objects.all().order_by('appointment_date')

    return render(request, 'appointment_list.html', {'appointments': appointments})


def edit_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST,instance= appointment)

        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm(instance=appointment)

    return render(request, 'edit_appointment.html', {
        'form': form, 'appointment': appointment
    })

def delete_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    if request.method == 'POST':
        appointment.delete()
        return redirect('appointment_list')

    return render(request, 'delete_appointment.html', {
        'appointment': appointment
    })

def add_disease(request):
    if request.method == 'POST':
        form = DiseaseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('disease_list')

    else:
        form = DiseaseForm()

    return render(request, 'add_disease.html', {'form': form})

def disease_list(request):
    diseases = Disease.objects.all().order_by('created_at')

    return render(request, 'disease_list.html', {
        'diseases': diseases
    })


def edit_disease(request, id):
    disease = Disease.objects.get(id=id)

    if request.method == "POST":
        form = DiseaseForm(request.POST, instance=disease)

        if form.is_valid():
            form.save()
            return redirect('disease_list')

    else:
        form = DiseaseForm(instance=disease)
    
    return render(request, 'edit_disease.html', {
        'form': form,
        'disease': disease
    }) 


def delete_disease(request, id):
    disease = Disease.objects.get(id = id)

    if request.method == "POST":
        disease.delete()
        return redirect('disease_list')

    return render(request, 'delete_disease.html', {
        'disease': disease
    })

def reports(request):
    total_doctors = Doctor.objects.count()
    total_patients = Patient.objects.count()
    total_appointments = Appointment.objects.count()
    total_diseases = Disease.objects.count()
    appointments = Appointment.objects.all().order_by('-created_at')
    context = {
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
        'total_diseases': total_diseases,
        'appointments': appointments,
    }
    return render(request, 'reports.html', context)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(
                request,
                'Login successful! Welcome to Hospital Management System.'
            )
            return redirect('home')

        else:
            messages.error(
                request,
                'Invalid username or password!'
            )

    return render(request, 'login.html')


def logout_view(request):
    logout(request)

    messages.success(
        request,
        'You have been logged out successfully!'
    )

    return redirect('login')

def staff_list(request):
    staff_members = Staff.objects.all().order_by('-id')
    return render(request, 'staff_list.html', {
        'staff_members': staff_members
    })


def add_staff(request):
    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = StaffForm()

    return render(request, 'add_staff.html', {'form': form})


def edit_staff(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = StaffForm(instance=staff)

    return render(request, 'edit_staff.html', {
        'form': form,
        'staff': staff
    })


def delete_staff(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':
        staff.delete()
        return redirect('staff_list')

    return render(request, 'delete_staff.html', {'staff': staff})