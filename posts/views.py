from django.shortcuts import render, get_object_or_404
from .models import Post


# Bosh sahifa
def home(request):
    return render(request, 'index.html')


# Postlar
def posts(request):
    postlar = Post.objects.all()
    return render(request, 'posts.html', {'postlar': postlar})


# Post detail
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})
