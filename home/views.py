from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Post
from .forms import PostUpdateForm, PostNewForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.utils.text import slugify




class HomeView(View):
    def get(self, request):
        posts = Post.objects.all()
        # posts = Post.objects.order_by('body')
        # posts = Post.objects.order_by('-created')
        return render(request, 'home/index.html', {'posts': posts})

class PostDetailView(View):
    def get(self, request, post_id, post_slug):
        # post = Post.objects.get(pk=post_id, slug=post_slug)
        post = get_object_or_404(Post, pk=post_id, slug=post_slug)
        return render(request, 'home/post_detail.html', {'post': post})

class PostDeleteView(LoginRequiredMixin, View):
    def get(self, request, post_id):
        # post = Post.objects.get(pk=post_id)
        post = get_object_or_404(Post, pk=post_id)
        if post.user.id == request.user.id:
            post.delete()
            messages.success(request, 'Post deleted.', extra_tags='alert-success')
        else :
            messages.error(request, 'You can not delete this post.', extra_tags='alert-warning')

        return redirect('home:home')

class PostUpdateView(LoginRequiredMixin, View):
    form_class = PostUpdateForm

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, pk=kwargs['post_id'])
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        post = self.post_instance
        if post.user.id != request.user.id:
            messages.error(request, 'You can not update this post.', extra_tags='alert-warning')
            return redirect('home:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(instance=post)
        return render (request, 'home/update_post.html', {'form': form})


    def post(self, request, post_id):
        post = self.post_instance
        form = self.form_class(request.POST, instance=post)
        if form.is_valid():
            updated_post = form.save(commit=False)
            updated_post.slug = slugify(form.cleaned_data['body'][:30])
            updated_post.save()
            messages.success(request, 'Post updated.', extra_tags='alert-success')
            return redirect('home:post_detail', post_id=post_id, post_slug=post.slug)

class PostNewView(LoginRequiredMixin, View):
    form_class = PostNewForm
    def get(self, request):
        form = self.form_class()
        return render (request, 'home/new_post.html', {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.slug = slugify(form.cleaned_data['body'][:30])
            new_post.user = request.user
            new_post.save()
            messages.success(request, 'Post created.', extra_tags='alert-success')
            return redirect('home:post_detail', new_post.id, new_post.slug)