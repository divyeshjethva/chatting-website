from django.shortcuts import render,redirect
from django.core.mail import send_mail
from django.conf import settings
import random
from .models import *

# Create your views here.

def index(request):
    return redirect('private')

def register(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            msg = "User is Already Exists"
            return render(request,'register.html',{'msg':msg})
        except:
            if request.POST['password'] == request.POST['cpassword']:
                User.objects.create(
                    name = request.POST['name'],
                    email = request.POST['email'],
                    bio = request.POST['bio'],
                    profile = request.FILES['profile'],
                    password = request.POST['password'],
                )
                return redirect(login)
            else:
                msg = "Password not match"
                return render(request,'register.html',{'msg':msg})
    else:
        return render(request,'register.html')

def login(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            if user.password == request.POST['password']:
                request.session['email'] = user.email
                return redirect('private')
            else:
                msg = "password not match"
                return render(request,'login.html',{'msg':msg})
        except:
            msg = "Email not found"
            return render(request,'login.html',{'msg':msg})
            
    else:
        return render(request,'login.html')

def otp(request):
    return render(request,'otp.html')

def profile(request):
    return render(request,'profile.html')

def logout(request):
    del request.session['email']
    return redirect('login')

def private(request):
    user = User.objects.get(email=request.session['email'])
    s = User.objects.all()
    m = msg.objects.all()
    if request.method == "POST":
        msg.objects.create(
            user = user,
            msg = request.POST['msg']
        )
        return redirect('private')
    else:
        return render(request,'private.html',{'m':m,'user':user,'s':s})
