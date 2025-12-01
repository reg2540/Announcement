from django.shortcuts import render
from .forms import PostForm
from .models import Post

# Create your views here.
def index(req) :
    posts = Post.objects.all()
    if req.method == "POST" :
        post = Post()
        form = PostForm(req.POST)
        if form.is_valid() :
            post.title = form.cleaned_data['title']
            post.content = form.cleaned_data['content']
            post.save()

    else :
        form = PostForm()
    return render(req, "stored_index.html", {'posts': posts, "form" : form })

def secure(req) :
    posts = Post.objects.all()
    if req.method == "POST" :
        post = Post()
        form = PostForm(req.POST)
        if form.is_valid() :
            post.title = form.cleaned_data['title']
            post.content = form.cleaned_data['content']
            post.save()

    else :
        form = PostForm()
    return render(req, "stored_secure.html", {'posts': posts,"form" : form })