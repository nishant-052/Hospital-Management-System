from django import forms
from .models import Doctor, Patient, Appointment, Disease, Staff

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields =[
            'name',
            'specialization',
            'email',
            'phone',
            'experience',
            'qualification',
        ]
        

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            'name',
            'age',
            'gender',
            'phone',
            'address',
            'disease'
        ]

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'doctor',
            'patient',
            'appointment_date',
            'appointment_time',
            'status',
            'reason',
        ]

        widgets = {
            'appointment_date' : forms.DateInput(attrs= {'type': 'date'}),
            'appointment_time' :forms.TimeInput(attrs = {'type': 'time'}),
            'reason' :forms.Textarea(attrs={'rows': 3}),
        }

class DiseaseForm(forms.ModelForm):
    class Meta:
        model =Disease
        fields =['name', 'symptoms', 'description', 'treatment']
        widgets = {
            'symptoms': forms.Textarea(attrs={'rows': 3}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'treatment': forms.Textarea(attrs={'rows': 3}),
        }


class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = [
            'name',
            'designation',
            'phone',
            'email',
            'salary',
        ]