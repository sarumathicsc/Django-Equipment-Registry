from django.shortcuts import render

def home(request):
    return render(request, 'student/home.html')

from django.shortcuts import render, redirect
from .forms import StudentForm

def register_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('register')

    else:
        form = StudentForm()

    return render(request, 'student/register.html', {'form': form})