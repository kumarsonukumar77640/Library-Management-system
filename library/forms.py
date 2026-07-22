from django import forms
from .models import Student, Book, IssueBook


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone']

        widgets = {
            "name":forms.TextInput(attrs={"class":"form-control", "placeholder":"Enter Name"}),
            "email":forms.EmailInput(attrs={"class":"form-control", "placeholder":"Enter Email"}),
            "phone":forms.TextInput(attrs={"class":"form-control", "placeholder":"Enter Phone"}),
        }

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = "__all__"   

        widgets = {
            "title":forms.TextInput(attrs={"class":"form-control", "placeholder":"Enter Book Title"}),
            "author":forms.TextInput(attrs={"class":"form-control", "placeholder":"Enter Author Name"}),
            "isbn":forms.NumberInput(attrs={"class":"form-control", "placeholder":"Enter ISBN"}),
            "quantity":forms.NumberInput(attrs={"class":"form-control", "placeholder":"Enter Total Quantity", "min":1}),
            "available":forms.NumberInput(attrs={"class":"form-control", "placeholder":"Available Books", "min":0}),
        } 

class IssueBookForm(forms.ModelForm):
    class Meta:
        model = IssueBook
        fields = ["student", "book"]


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"                