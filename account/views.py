from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import UserRegistrationForm, UserLoginForm, EditUserForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from home.models import Post
from .models import Relation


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

    def setup(self, request, *args, **kwargs):
        # None is the alternative
        self.next = request.GET.get('next', None)
        return super().setup(request, *args, **kwargs)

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
            user = authenticate(request, username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful', extra_tags='alert-success')

                if self.next:
                    return redirect(self.next)

                return redirect('home:home')
            messages.error(request, 'Invalid username or password', extra_tags='alert-danger')
        return render(request, self.template_name, {'form': form})

class UserLogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Logged out successfully', extra_tags='alert-success')
        return redirect('home:home')

class UserProfileView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        # posts = Post.objects.filter(user=user)
        posts = user.posts.all()
        is_following = Relation.objects.filter(from_user=request.user, to_user=user).exists()
        return render(request, 'account/profile.html', {'user': user, 'posts': posts, 'is_following': is_following})

class UserFollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = User.objects.get(pk=user_id)
        if Relation.objects.filter(from_user=request.user, to_user=user).exists():
            messages.error(request, 'You are already following', extra_tags='alert-danger')
        else :
            Relation.objects.create(from_user=request.user, to_user=user)
            messages.success(request, 'User followed', extra_tags='alert-success')
        return redirect('account:profile', user_id)



class UserUnfollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = User.objects.get(pk=user_id)
        rel = Relation.objects.filter(from_user=request.user, to_user=user)
        if not rel.exists():
            messages.error(request, 'You are not following', extra_tags='alert-danger')
        else :
            rel.delete()
            messages.success(request,'User unfollowed', extra_tags='alert-success')
        return redirect('account:profile', user_id)

class EditUserView(LoginRequiredMixin, View):
    form_class = EditUserForm

    def get(self, request):
        form = self.form_class(instance=request.user.profile, initial={'email':request.user.email})
        return render(request, 'account/edit_profile.html', {'form': form})

    def post(self, request):
        form = self.form_class(request.POST, instance=request.user.profile)
        if form.is_valid():
            form.save()
            cd = form.cleaned_data
            request.user.email = cd['email']
            request.user.save()
            messages.success(request, 'Profile updated', extra_tags='alert-success')
        return redirect('account:profile', request.user.id)