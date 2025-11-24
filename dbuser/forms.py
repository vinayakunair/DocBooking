from django import forms
from .models import CustomUser
from django.contrib.auth.forms import UserCreationForm

from .models import Patientprofile, Docprofile, Booking


class RegUser(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            'username', 'email',
        ]


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patientprofile
        # fields = ['name','email']
        exclude = ['user']


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Docprofile
        fields = '__all__'


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        exclude = ['patient', 'doctor', 'book_status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }
