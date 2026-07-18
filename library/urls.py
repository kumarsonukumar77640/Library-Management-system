from django.urls import path
from . import views 


urlpatterns = [

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Book
    path('book_list', views.book_list, name='book_list'),
    path('add/', views.add_book, name='add_book'),
    path('update/<int:id>/', views.update_book, name='update_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),
    
    # Student
    path('student/', views.student_list, name='student_list'),
    path('student/add/', views.add_student, name='add_student'),
    path('student/update/<int:id>/', views.update_student, name='update_student'),
    path("student/delete/<int:id>/", views.delete_student, name='delete_student'),

    #IssueBook
    path("issue/", views.issue_list, name='issue_list'),
    path("issue/add/", views.issue_book, name='issue_book'),
    path("return/<int:id>/", views.return_book, name='return_book'),
]