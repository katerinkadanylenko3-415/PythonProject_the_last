from django.shortcuts import render

def index_view(request):
    return render(request, 'index.html')

def blog_view(request):
    return render(request, 'blog.html')

def archives_view(request):
    return render(request, 'archives.html')

def page_view(request):
    return render(request, 'page.html')

def single_view(request):
    return render(request, 'single.html')

def demo_view(request):
    return render(request, 'demo.html')