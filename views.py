from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Post, Comment, Tag
from django.db.models import Q


def homepage(request):
    posts = Post.objects.all()[:3]
    return render(request, 'index.html', {'posts': posts})


def post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(active=True)
    new_comment = None
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        body = request.POST.get('body')
        
        if name and email and body:
            new_comment = Comment.objects.create(
                post=post,
                name=name,
                email=email,
                body=body
            )
    
    return render(request, 'post.html', {
        'post': post,
        'comments': comments,
        'new_comment': new_comment
    })


def about(request):
    return render(request, 'about.html')


def search(request):
    query = request.GET.get('q')
    results = []
    
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(body__icontains=query)
        )
    
    return render(request, 'search.html', {'results': results, 'query': query})


def postlist(request):
    posts_list = Post.objects.all()
    paginator = Paginator(posts_list, 6)
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    return render(request, 'homepage.html', {'object_list': posts})


def allposts(request):
    posts = Post.objects.all()
    return render(request, 'allposts.html', {'posts': posts})


def tags_list(request):
    tags = Tag.objects.all()
    return render(request, 'tags_list.html', {'tags': tags})