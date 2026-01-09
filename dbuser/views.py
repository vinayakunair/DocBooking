from django.shortcuts import render, redirect

from .forms import RegUser

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import PatientForm, DoctorForm, BookingForm
from .models import Patientprofile, Docprofile, CustomUser,Booking
# Create your views heredef register


def patient_register(request):
    if request.method == 'POST':
        form = RegUser(request.POST)
        if form.is_valid():
            patient = form.save()
            Patientprofile.objects.create(user=patient)
            return redirect('/')
    else:
        form = RegUser()
    return render(request, 'register.html', {'form': form})


def doctor_register(request):
    if request.method == 'POST':
        form = RegUser(request.POST)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.role = 'doctor'
            doc.save()

            Docprofile.objects.create(user=doc)
            return redirect(dashboard)
    else:
        form = RegUser()
    return render(request, 'docreg.html', {'form': form})


def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(dashboard)
    return render(request, 'login.html')


def dashboard(request):
    if request.user.role == 'doctor':
        return redirect(doctor_dashboard)
    if request.user.role == 'patient':
        return redirect(patient_dashboard)
    pass


def doctor_dashboard(request):
    if request.user.role != 'doctor':
        return redirect(errror)

    pro = Docprofile.objects.get(user=request.user)
    book = Booking.objects.filter(doctor=request.user)
    
    return render(request, 'doctor.html', {'pro': pro, 'book': book})




def patient_dashboard(request):
    if request.user.role != 'patient':
        return redirect(errror)
    else:
        doctors = CustomUser.objects.filter(role='doctor')
        pro = Patientprofile.objects.get(user=request.user)
        return render(request, 'patient.html', {'pro': pro, 'doc': doctors})


def errror(request):
    return render(request, 'error.html')


def update_patient_profile(request, pid):
    patient = Patientprofile.objects.get(id=pid)
    if request.method == 'POST':
        form = PatientForm(request.POST, request.FILES, instance=patient)
        if form.is_valid():

            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect(patient_dashboard)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'update_patient_profile.html', {'form': form})

@login_required(login_url='/user/login')
def book_now(request, did):
    doc = CustomUser.objects.get(id=did)
    pat = request.user
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.doctor = doc
            data.patient = pat
            data.save()
            return redirect(patient_dashboard)
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})



def mybooking(request):
    book =Booking.objects.filter(patient = request.user)

    return render(request,'mybookings.html',{'book':book})


def acceptbooking(request,bid):
    boo = Booking.objects.get(id=bid)
    boo.book_status='approved'
    boo.save()
    return redirect(dashboard)


def rejectbooking(request,bid):
    boo= Booking.objects.get(id=bid)
    boo.book_status = 'rejected'
    boo.save()
    return redirect(dashboard)



