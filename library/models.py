from django.db import models
from django.utils import timezone

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    quantity = models.PositiveIntegerField()
    available = models.PositiveIntegerField()

    def __str__(self):
        return self.title
    

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(default=timezone.now)
    

    def __str__(self):
        return self.name


class IssueBook(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    issue_date = models.DateField(default=timezone.now)
    return_date = models.DateField(null=True, blank=True)

    returned = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.student} - {self.book}"

