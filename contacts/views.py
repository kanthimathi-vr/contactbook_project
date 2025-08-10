

# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()

            # Send email to admin
            subject = f'New Contact Added: {contact.name}'
            message = f'''
Name: {contact.name}
Email: {contact.email}
Phone: {contact.phone}
Message: {contact.message}
            '''
            send_mail(subject, message, settings.EMAIL_HOST_USER, [settings.ADMIN_EMAIL])

            return redirect('success')
    else:
        form = ContactForm()

    return render(request, 'contacts/add_contact.html', {'form': form})

def success(request):
    return render(request, 'contacts/success.html')
