from django.shortcuts import render
from django.views import View
from .forms import UserRegistrationForm



class RegisterView(View):
    def get(self, request):
        newform = UserRegistrationForm()
        return render(request, 'account/register.html', {'form': newform})
    def post(self, request):
        pass