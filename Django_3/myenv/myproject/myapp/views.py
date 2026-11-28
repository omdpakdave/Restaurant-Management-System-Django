from django.shortcuts import render,redirect
from .models import *

# Create your views here.


def admin(request):
  return render(request,'admin.html')

def index(request):
  return render(request,'index.html')

def menu(request):
  return render(request,'menu.html')

def about(request):
  return render(request,'about.html')

def book(request):
  return render(request,'book.html')

def contact(request):
  return render(request,'contact.html')

def signup(request):
  if request.method == 'POST':
        try:
            user = User.objects.get(email=request.POST['email'])
            msg = 'Email already exists'
            return render(request, 'signup.html', {'msg': msg})

        except:   
            if request.POST['password'] == request.POST['cpassword']:
                User.objects.create(
                    username=request.POST['username'],
                    email=request.POST['email'],
                    mobile=request.POST['mobile'],
                    password=request.POST['password']
                )
                msg = 'signup successfully'
                return render(request, 'signup.html', {'msg': msg})
            else:
                msg = 'Password and Confirm Password do not match'
                return render(request, 'signup.html', {'msg': msg})   

    
  else:
      return render(request,'signup.html')
  

def login(request):
   if request.method == 'POST':
    try:
        user = User.objects.get(email=request.POST['email'])

        if user.password == request.POST['password']:
            request.session['email'] = user.email
            return redirect('index')

        else:
            msg = 'Password does not match'
            return render(request, 'login.html', {'msg': msg})

    except:
        msg = 'Email does not exist'
        return render(request, 'login.html', {'msg': msg})

   else:
       return render(request,'login.html')
   
def logout(request):
    if 'email' in request.session:
        del request.session['email']

    return redirect('login')