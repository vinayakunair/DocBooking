from django.urls import path
from .views import *
urlpatterns = [
    path('register', patient_register),
    path('docreg', doctor_register),
    path('login', loginpage),
    path('doctor', doctor_dashboard),
    path('patient', patient_dashboard),
    path('error', errror),
    path('dashboard', dashboard),
    path('edit_patient/<int:pid>', update_patient_profile, name='edit_patient'),
    path('book_now/<int:did>', book_now, name='book_now'),
    path('mybookings', mybooking, name='my_books'),
    path('accept/<int:bid>/',acceptbooking,name='accept_booking'),
    path('reject/<int:bid>/',rejectbooking,name='reject_booking'),

]
