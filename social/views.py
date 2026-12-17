from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post
from .models import Post, Comment, Like, Follow


def home(request):

    posts = Post.objects.select_related('user').order_by('-created_at')

    return render(request, 'social/home.html', {
        'posts': posts
    })


def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            user.email = request.POST.get('email')
            user.save()

            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'social/register.html', {'form': form})

@login_required
def profile_view(request):
    profile = request.user.profile

    return render(request, 'social/profile.html', {
        'profile': profile
    })

@login_required
def edit_profile(request):

    profile = request.user.profile

    if request.method == 'POST':
        profile.bio = request.POST.get('bio')
        profile.save()

        messages.success(request, 'Profile updated successfully!')

        return redirect('profile')

    return render(request, 'social/edit_profile.html', {
        'profile': profile
    })

@login_required
def create_post(request):

    if request.method == 'POST':
        content = request.POST.get('content')

        if content:
            Post.objects.create(
                user=request.user,
                content=content
            )

            messages.success(request, 'Post published successfully!')

            return redirect('home')

    return render(request, 'social/create_post.html')

@login_required
def add_comment(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == 'POST':
        content = request.POST.get('content')

        if content:
            Comment.objects.create(
                post=post,
                user=request.user,
                content=content
            )

    return redirect('home')

@login_required
def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == 'POST':

        like = Like.objects.filter(
            post=post,
            user=request.user
        )

        if like.exists():
            like.delete()
        else:
            Like.objects.create(
                post=post,
                user=request.user
            )

    return redirect('home')

@login_required
def follow_user(request, user_id):

    target_user = User.objects.get(id=user_id)

    if request.method == 'POST' and request.user != target_user:

        follow = Follow.objects.filter(
            follower=request.user,
            following=target_user
        )

        if follow.exists():
            follow.delete()
        else:
            Follow.objects.create(
                follower=request.user,
                following=target_user
            )

    return redirect('home')