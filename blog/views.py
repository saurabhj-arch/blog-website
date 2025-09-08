from django.shortcuts import render, redirect
from .models import Post
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

def home(request):
    return HttpResponse("blog homepage yeeeeeee")

@login_required
def createpost(request):
    if request.method == 'POST':
        post = Post.objects.create(
                title = request.POST.get('title'),
                content = request.POST.get('content'),
                author = request.user
                )
        return redirect('Homepage') 

    return render(request, 'create_post.html')
# Create your views here.
