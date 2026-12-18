from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization =models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=15)
    experience=models.IntegerField() 
    qualification=models.CharField(max_length=100)
    joining_date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age= models.IntegerField()
    gender= models.CharField(max_length=20)
    phone= models.CharField(max_length=15)
    address= models.TextField()
    disease = models.CharField(max_length=200)
    admission_date= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    ]

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)

    appointment_date = models.DateField()

    appointment_time = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    reason = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.patient.name} - {self.doctor.name}"

class Disease(models.Model):
    name = models.CharField(max_length=100)
    symptoms = models.TextField()
    description = models.TextField()
    treatment = models.TextField()
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Staff(models.Model):
    name = models.CharField(max_length=100)
    designation= models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date= models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name