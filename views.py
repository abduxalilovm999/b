from django.shortcuts import render, redirect
from .models import Course, Students

# Barcha kurslar
def index(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

# Yangi kurs qo'shish
def add_course(request):
    if request.method == "POST":
        title = request.POST.get("title")
        desc = request.POST.get("desc")
        if title:
            Course.objects.create(title=title, desc=desc)
            return redirect('index')
        else:
            error = "Kurs nomini kiriting!"
            return render(request, 'add_course.html', {'error': error})
    return render(request, 'add_course.html')
