from django.contrib import admin
from .models import Course, Students

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'created_at')  
    search_fields = ('title',)

@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'course')
    search_fields = ('name',)
