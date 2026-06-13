from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Post, Comment

@login_required
def update_post(request, pk):

    post = Post.objects.get(id=pk)

    # faqat owner
    if request.user != post.user:
        return redirect('/')

    if request.method == "POST":

        post.title = request.POST.get('title')
        post.description = request.POST.get('description')

        if request.FILES.get('image'):
            post.image = request.FILES.get('image')

        post.save()

        return redirect(f'/post/{post.id}/')

    return render(request, 'update.html', {
        'post': post
    })


# =========================
# HOME
# =========================
def home(request):

    query = request.GET.get('q')

    if query:
        posts = Post.objects.filter(
            user__username__icontains=query
        ).order_by('-id')

    else:
        posts = Post.objects.all().order_by('-id')

    return render(request, 'home.html', {
        'posts': posts
    })

# =========================
# REGISTER (AUTO LOGIN)
# =========================
def register(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # user create or get
        user, created = User.objects.get_or_create(username=username)

        user.set_password(password)
        user.save()

        # auto login (sen xohlagan narsa)
        login(request, user)

        return redirect('home')

    return render(request, 'register.html')


# =========================
# LOGIN
# =========================
def login_view(request):

    error = ""

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            error = "Username yoki password noto‘g‘ri"

    return render(request, 'login.html', {'error': error})


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect('home')


# =========================
# CREATE POST
# =========================
@login_required
def create_post(request):

    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        Post.objects.create(
            user=request.user,
            title=title,
            description=description,
            image=image
        )

        return redirect('home')

    return render(request, 'create.html')


# =========================
# DETAIL + COMMENT
# =========================
def detail(request, pk):

    post = Post.objects.get(id=pk)

    if request.method == "POST":

        if request.user.is_authenticated:

            text = request.POST.get('text')

            if text:

                Comment.objects.create(
                    post=post,
                    user=request.user,
                    text=text
                )

            return redirect(f'/post/{pk}/')

    comments = post.comments.all().order_by('-id')

    return render(request, 'detail.html', {
        'post': post,
        'comments': comments
    })
# =========================
# DELETE POST (OWNER ONLY)
# =========================
@login_required
def delete_post(request, pk):

    post = get_object_or_404(Post, id=pk)

    if post.user == request.user:
        post.delete()

    return redirect('home')