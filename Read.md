<!-- 1--- In views.py --to write code using class -->
from django.views.generic import ListView,DetailView

class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        posts = Post.objects.filter(published_at__isnull=False).order_by(
            "-published_at"
        )
        return posts


class PostDetailView(DetailView):
    model = Post
    template_name = "post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        queryset = Post.objects.filter(pk=self.kwargs["pk"],published_at__isnull=False)
        return queryset
    
from django.contrib.auth.mixins import LoginRequiredMixin
class DraftListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "draft_list.html"
    context_object_name = "posts" 

    def get_queryset(self):
        queryset = Post.objects.filter(published_at__isnull=True)
        return queryset