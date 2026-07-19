from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView

# Create your views here.

class UserLoginView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True


class UserLogoutView(LogoutView):
    pass
    
