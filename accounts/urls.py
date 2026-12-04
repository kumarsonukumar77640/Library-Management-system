from django.urls import path
from . import views
from .views import UserLoginView, UserLogoutView

urlpatterns = [
    path('register/', views.register, name='register'),
    path("login/", UserLoginView.as_view(), name='login'),
    path("logout/", UserLogoutView.as_view(), name='logout'),
    path("profile/", views.profile, name='profile'),
    

]