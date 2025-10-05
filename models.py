from django.db import models
from django.utils import timezone

class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    # desc = models.TextField(default="")
    created_at = models.DateTimeField(default=timezone.now)  # ✅ faqat default

    def __str__(self):
        return self.title


class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="students")

    def __str__(self):
        return self.name
