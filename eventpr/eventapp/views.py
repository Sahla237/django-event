from django.shortcuts import render,redirect
from .models import Event
from .forms import BookingForm
from django.contrib import messages
from django.contrib import auth
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def events(request):
    dict_eve ={
        'eve':Event.objects.all()
    }
    return render(request,'events.html',dict_eve)
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    form = BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            return redirect('/')   # ✅ removed message
        else:  
            messages.info(request,"Invalid")
            return redirect('login-page')
    return render(request,'log.html')


def contact(request):
    # Only set success=True after form submission
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save to database
        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        # Send email
        send_mail(
            subject=f"New Contact Message from {name}",
            message=f"Name: {name}\nEmail: {email}\nMessage:\n{message}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[settings.EMAIL_HOST_USER],
        )

        return render(request, 'contact.html', {'success': True})  # Only here

    # For GET request, do not pass 'success'
    return render(request, 'contact.html')