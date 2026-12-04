from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Student, IssueBook
from .forms import BookForm, StudentForm, IssueBookForm
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from django.core.paginator import Paginator
from django.db.models import Sum
from datetime import date, datetime, timedelta
from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.contrib.auth.decorators import login_required

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .serializers import StudentSerializer, BookSerializer, IssueBookSerializer
from rest_framework.exceptions import ValidationError
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


# Create your views here.




# Book List
@login_required
def book_list(request):
    query = request.GET.get("query", "")

    books = Book.objects.all().order_by("-id")

    
    
    

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query)
        )

    sort = request.GET.get("sort", "")
    if sort:
        books = books.order_by(sort)    

    total_books = books.count()    

    paginator = Paginator(books, 5) # 5 books per page

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)    

    context = {
        'page_obj':page_obj,
        'query':query,
        "total_books":total_books,
        "sort":sort,    
        }

    return render(request, 'library/book_list.html', context)


# Add Book

@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Book Added Successfully")
            return redirect("book_list")
        
    else:
        form = BookForm()

    return render(request, 'library/book_add.html', {'form':form})        



# Update Book

@login_required
def update_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            messages.success(request, "Book Updated successfully")
            return redirect("book_list")
        
    else:
        form = BookForm(instance=book)  

    return render(request, "library/update_book.html", {'form':form})      
        


# Delete Book

@login_required
def delete_book(request, id):
    book = get_object_or_404(Book, id=id) 

    if request.method == "POST":
        book.delete()
        messages.success(request, 'Book deleted Successfully')
        return redirect('book_list')
    
    return render(request, "library/book_delete.html", {'book':book})



# student list

@login_required
def student_list(request):
    students = Student.objects.all()

    query = request.GET.get("query", "")

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query)
        )

    sort = request.GET.get("sort", "")  

    if sort:
        students = students.order_by(sort)  

    total_student = students.count()

    

    paginator = Paginator(students, 5) # 5 student per page

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj':page_obj,
        'total_student':total_student,
        "query":query,
        "sort":sort
    }
    
    
    return render(request, "student/student_list.html", context)

# Add Student

@login_required
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student Added Successfully')
            return redirect("student_list")
        
    else:
        form = StudentForm()    
    return render(request, "student/add_student.html", {'form':form})



# update Student

@login_required
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student Updated Successfully')
            return redirect('student_list')
        
        
    else:
        form = StudentForm(instance=student) 

    return render(request, 'student/update_student.html', {'form':form})   


# Delete Student

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student Deleted Successfully")
        return redirect('student_list')
    
    else:
        return render(request, "student/delete_student.html", {'student':student})


# Issue Book

@login_required
def issue_book(request):

    if request.method == "POST":
        form = IssueBookForm(request.POST)

        if form.is_valid():
            issue = form.save(commit=False)
            book = issue.book

            if IssueBook.objects.filter(
                student = issue.student,
                book = issue.book,
                returned = False
            ).exists():
                
                messages.error(request, "This student already has this book issued.")
                return redirect('issue_book')

            if book.available > 0:
                book.available -= 1
                book.save()

                issue.save()

                

                
                
                messages.success(request, "Book issued successfully.")

                return redirect('issue_list')
            

            else:
                messages.error(request, "Book is not available")

    else:
        form = IssueBookForm()

    return render(request, 'library/issue_book.html', {'form':form})            
    

# Isssue List

@login_required
def issue_list(request):
    issues = IssueBook.objects.select_related("student", 'book')

    #search
    query = request.GET.get("query", "")

    if query:
        issues = issues.filter(
            Q(student__name__icontains=query) |
            Q(book__title__icontains=query)
        )

    # status Filter
    status = request.GET.get("status", "")

    if status == "issued":
        issues = issues.filter(returned=False) 

    elif status == "returned":
        issues = issues.filter(returned=True)  

    paginator = Paginator(issues, 5) # 5 issued book per page

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)


    context = {
        "page_obj":page_obj,
        "query":query,
        "status":status,
    }

   
    

    return render(request, "library/issue_list.html", context)




# Return Book


@login_required
def return_book(request, id):
    issue = get_object_or_404(IssueBook, id=id)

    if not issue.returned:
        issue.returned = True
        issue.return_date = timezone.now().date()
        issue.save()

        book = issue.book
        book.available +=1 
        book.save()
        messages.success(request, "Book returned successfully.")

    return redirect("issue_list")    




# Dashboard

@login_required
def dashboard(request):

    today = timezone.now().date()

    
    

    total_books = Book.objects.aggregate(
        total=Sum("quantity")
    )["total"] or 0
    

    total_students = Student.objects.count()

    issued_books = IssueBook.objects.filter(returned=False).count()

    returned_books = IssueBook.objects.filter(returned=True).count()

    available_books = Book.objects.aggregate(
        total=Sum("available")
    )['total'] or 0

    today_issues = IssueBook.objects.filter(issue_date=today).count()

    today_returns = IssueBook.objects.filter(return_date=today).count()

    recent_issues = IssueBook.objects.select_related('student', 'book').order_by('-issue_date')

    overdue_count = IssueBook.objects.filter(
        returned=False,
        return_date__isnull=False,
        return_date__lt=today
    ).count()

    

    query = request.GET.get("query")

    if query:
        recent_issues = recent_issues.filter(
            Q(book__title__icontains=query) |
            Q(student__name__icontains=query)
        )

    status = request.GET.get('status')

    if status == "issued":
        recent_issues = recent_issues.filter(returned=False)

    elif status == "returned":
        recent_issues = recent_issues.filter(returned=True)

    # Date Filter
    date_filter = request.GET.get("date_filter") 

    if date_filter == "today":
        recent_issues = recent_issues.filter(
            issue_date=today
        )  
    elif date_filter == "week":
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)

        recent_issues = recent_issues.filter(
            issue_date__range=[week_start, week_end]
        )  

    elif date_filter == "month":
        recent_issues = recent_issues.filter(
            issue_date__year=today.year,
            issue_date__month=today.month
        )               


    paginator = Paginator(recent_issues, 5)

    page_number = request.GET.get("page")

    recent_issues = paginator.get_page(page_number)    

    latest_books = Book.objects.order_by("-id")[:5]

    overdue_books = (
        IssueBook.objects.filter(
            returned=False, 
            return_date__isnull=False,
            return_date__lt=date.today()
                                
        )
        .select_related("book", "student")
        .order_by("return_date") 

    )

    

    

    recent_activity = (
        IssueBook.objects
        .select_related("book", "student")
        .order_by("-issue_date")[:8]
    )

    top_books = (
        Book.objects
        .annotate(issue_count=Count("issuebook"))
        .order_by("-issue_count")[:5]
    )



    

    top_students = (
        Student.objects
        .annotate(total_issues=Count("issuebook"))
        .order_by("-total_issues")[:5]
    )

    monthly_issues = (
        IssueBook.objects
        .annotate(month=TruncMonth("issue_date"))
        .values("month")
        .annotate(total=Count("id"))
        .order_by("month")
    )

    months = [item["month"].strftime("%b") for item in monthly_issues]
    totals = [item["total"] for item in monthly_issues] 
    

    latest_students = Student.objects.order_by("-id")[:5]

    new_student = Student.objects.filter(
        created_at__date=timezone.localdate()
    ).order_by("-created_at").first() or 0

    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = "Good Morning"
    elif current_hour < 17:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"    


    today = date.today()

    # available percentage   
    available_percentage = 0

    if total_books > 0:
        available_percentage = round((available_books / total_books) * 100)

    # issued percentage
    issued_percentage = 0
    if total_books > 0:
        issued_percentage = round(
            (issued_books / total_books) * 100
        )




    context = {
        'total_books':total_books,
        'total_students':total_students,
        'issued_books':issued_books,
        'returned_books':returned_books,
        'available_books': available_books,
        'today_issues':today_issues,
        'today_returns':today_returns,
        'recent_issues':recent_issues,
        'latest_books':latest_books,
        "overdue_books":overdue_books,
        "recent_activity":recent_activity,
        "top_books":top_books,
        "months":months,
        "totals":totals,
        "latest_students":latest_students,
        "greeting":greeting,
        "today":today,
        "query":query,
        "available_percentage":available_percentage,
        "issued_percentage": issued_percentage,
        "context_query":request.GET.urlencode(),
        "overdue_count":overdue_count,
        "top_students":top_students,
        "new_student":new_student
        
    }

    return render(request, "library/dashboard.html", context)


class StudentListCreateAPIView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class BookListCreateAPIView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer            


class IssueBookListCreateAPIView(generics.ListCreateAPIView):
    queryset = IssueBook.objects.all()
    serializer_class = IssueBookSerializer


    def perform_create(self, serializer):
        student = serializer.validated_data["student"]
        book = serializer.validated_data["book"]

        # check if the student has already has this book issued
        if IssueBook.objects.filter(
            student=student,
            book=book,
            returned=False
        ).exists():
            raise ValidationError('This student has already issued this book.')



       # check if book is available or not
        if book.available <= 0:
            raise ValidationError("Book is not available.")

        book.available -= 1
        book.save()

        serializer.save()


        



class ReturnBookAPIView(APIView):

    def patch(self, request, pk):
        issue = get_object_or_404(IssueBook, pk=pk)

        if issue.returned:
            return Response(
                {"message":"Book is already returned."},
                status=status.HTTP_400_BAD_REQUEST
            )

        issue.returned = True
        issue.return_date = timezone.now().date()

        book = issue.book
        book.available += 1

        issue.save()
        book.save()

        return Response(
            {"message":"Book returned successfully."},
            status=status.HTTP_200_OK
        )




