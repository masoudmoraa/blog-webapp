from django.shortcuts import render, redirect
from django.views import View
from .forms import UserRegistrationForm
from django.contrib.auth.forms import User
from django.contrib import messages



class RegisterView(View):
    form_class = UserRegistrationForm
    template_name = 'account/register.html'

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