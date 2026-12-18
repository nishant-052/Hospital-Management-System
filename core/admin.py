from django.contrib import admin
from .models import Doctor, Patient, Appointment, Disease, Staff


admin.site.register(Doctor)
admin.site.register(Patient)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'patient',
        'doctor',
        'appointment_date',
        'appointment_time',
        'status',
    )

    list_filter = ('status', 'appointment_date')

    list_editable = ('status',)


admin.site.register(Disease)
admin.site.register(Staff)