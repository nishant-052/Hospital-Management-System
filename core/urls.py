from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-doctor/', views.add_doctor, name='add_doctor'),
    path('edit-doctor/<int:id>/', views.edit_doctor, name= 'edit_doctor'),
    path('delete-doctor/<int:id>/', views.delete_doctor, name = 'delete_doctor'),
    path('doctor-list/', views.doctor_list, name='doctor_list'),
    path('patient-list/', views.patient_list, name = 'patient_list'),
    path('add-patient/', views.add_patient, name = 'add_patient'),
    path('edit-patient/<int:id>/', views.edit_patient, name = 'edit_patient'),
    path('delete_patient/<int:id>/', views.delete_patient, name='delete_patient'),
    path('add-appointment/', views.add_appointment, name = 'add_appointment'),
    path('appointment-list/', views.appointment_list, name='appointment_list'),
    path('edit-appointment/<int:id>/', views.edit_appointment, name= 'edit_appointment'),
    path('delete-appointment/<int:id>/', views.delete_appointment, name='delete_appointment'),
    path('add-disease/', views.add_disease, name='add_disease'),
    path('disease-list/', views.disease_list, name='disease_list'),
    path('edit-disease/<int:id>/', views.edit_disease, name = 'edit_disease'),
    path('delete-disease/<int:id>/', views.delete_disease, name= 'delete_disease'),
    path('reports/', views.reports, name = 'reports'),
    path('login/', views.login_view, name= 'login'),
    path('logout/', views.logout_view, name='logout'),
    path('staff-list/', views.staff_list, name = 'staff_list'),
    path('add-staff/', views.add_staff, name = 'add_staff'),
    path('edit-staff/<int:id>/', views.edit_staff, name = 'edit_staff'),
    path('delete-staff/<int:id>/', views.delete_staff, name = 'delete_staff'),

]