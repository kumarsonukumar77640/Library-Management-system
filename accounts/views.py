from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView
from .forms import UserLoginForm

# Create your views here.

class UserLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = UserLoginForm
    redirect_authenticated_user = True


class UserLogoutView(LogoutView):
    pass



# profile
def profile(request):
    return render(request, 'accounts/profile.html')
    
