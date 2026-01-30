from django.views import View
from django.shortcuts import render
from .models import Post

class PostListView(View):
    def get(self, request):
        # Fetch all posts from database
        all_posts = Post.objects.all()

        # Send data to template
        context = {
            'all_posts': all_posts
        }

        return render(request, 'blog/post_list.html', context)