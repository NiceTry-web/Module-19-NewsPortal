from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import News, Article

#Список новостей с постраничным выводом#

class NewsListView(ListView):
    model = News
    template_name = 'news/news_list.html'
    context_object_name = 'news_list'
    paginate_by = 10

#Поиск#

class NewsSearchView(ListView):
    model = News
    template_name = 'news/news_search.html'
    context_object_name = 'news_list'

    def get_queryset(self):
        queryset = super().get_queryset()
        title = self.request.GET.get('title')
        author = self.request.GET.get('author')
        date = self.request.GET.get('date')

        if title:
            queryset = queryset.filter(title__icontains=title)
        if author:
            queryset = queryset.filter(author__username__icontains=author)
        if date:
            queryset = queryset.filter(created_at__date__gte=date)
        return queryset

#изменение удаление новостей#

class NewsCreateView(CreateView):
    model = News
    fields = ['title', 'content', 'author']
    template_name = 'news/news_form.html'
    success_url = reverse_lazy('news_list')

class NewsUpdateView(UpdateView):
    model = News
    fields = ['title', 'content', 'author']
    template_name = 'news/news_form.html'
    success_url = reverse_lazy('news_list')

class NewsDeleteView(DeleteView):
    model = News
    template_name = 'news/news_confirm_delete.html'
    success_url = reverse_lazy('news_list')

#изменение удаление артикулов#

class ArticleCreateView(CreateView):
    model = Article
    fields = ['title', 'content', 'author']
    template_name = 'news/article_form.html'
    success_url = reverse_lazy('news_list')

class ArticleUpdateView(UpdateView):
    model = Article
    fields = ['title', 'content', 'author']
    template_name = 'news/article_form.html'
    success_url = reverse_lazy('news_list')

class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'news/article_confirm_delete.html'
    success_url = reverse_lazy('news_list')
