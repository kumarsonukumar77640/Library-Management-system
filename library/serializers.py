from rest_framework import serializers
from .models import Student, Book, IssueBook

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book   
        fields = '__all__'  

class IssueBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = IssueBook
        fields = '__all__'           