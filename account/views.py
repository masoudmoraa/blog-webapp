from django.shortcuts import render, redirect
from django.views import View
from .forms import UserRegistrationForm, UserLoginForm
from django.contrib.auth.forms import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


class UserRegisterView(View):
    form_class = UserRegistrationForm
    template_name = 'account/register.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home:home')
        else :
            return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        newform = self.form_class()
        return render(request, self.template_name, {'form': newform})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            User.objects.create_user(username=cd['username'], email=cd['email'], password=cd['password1'])
            messages.success(request, 'Account created', extra_tags='alert-success')
            return redirect('home:home')
        return render(request, self.template_name, {'form': form})

class UserLoginView(View):
    form_class = UserLoginForm
    template_name = 'account/login.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home:home')
        else :
            return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        newform = self.form_class()
        return render(request, self.template_name, {'form': newform})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful', extra_tags='alert-success')
                return redirect('home:home')
            messages.error(request, 'Invalid username or password', extra_tags='alert-danger')
        return render(request, self.template_name, {'form': form})

class UserLogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Logged out successfully', extra_tags='alert-success')
        return redirect('home:home')