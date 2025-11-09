from django.shortcuts import render
from .forms import AdmissionForm
from .models import Admission

def admission(request):
    message = ''
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            Admission.objects.create(
                name=form.cleaned_data['name'],
                age=form.cleaned_data['age'],
                student_class=form.cleaned_data['student_class'],
                phone=form.cleaned_data['phone']
            )
            message = f"Thank you {form.cleaned_data['name']}! Your admission form has been submitted successfully."
            form = AdmissionForm()  # clear form
    else:
        form = AdmissionForm()
    return render(request, 'admission.html', {'form': form, 'message': message})
def home(request):
    return render(request, 'home.html')
def contact(request):
    return render(request,'contact.html')
def about(request):
    return render(request,'about.html')