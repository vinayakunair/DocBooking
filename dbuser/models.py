from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    username = models.CharField(max_length=20,unique=True)
    email = models.CharField(unique=True)

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient','Patient'),

    )
    role = models.CharField(max_length=10,choices=ROLE_CHOICES, default='patient')


class Docprofile(models.Model):
    spec = (
        ('Cardiology', 'Cardiology'),
        ('Gastroenterology', 'Gastroenterology'),
        ('Hematology', 'Hematology')
    )

    specilization = models.CharField(choices=spec)
    profile_pic = models.ImageField(upload_to='doctors')
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username


class Patientprofile(models.Model):

    age = models.IntegerField(null=True)
    des = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.IntegerField(null=True)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username
    


class Booking(models.Model):
    status = (
        ('pending', 'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected')
    )

    patient = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name='patient_data')
    doctor = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name='doctor_data')
    symtoms = models.TextField()
    date = models.DateField()
    book_status = models.CharField(choices=status, default='pending')