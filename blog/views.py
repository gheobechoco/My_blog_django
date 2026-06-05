from django.shortcuts import render, get_object_or_404, redirect
from .models import Article, Comment
from django.db import models

def home(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'articles': articles})

def detail(request, id_article):
    article = get_object_or_404(Article, id=id_article)
    # Récupérer les articles de la même catégorie (exclure l'article courant)
    related_articles = Article.objects.filter(category=article.category).exclude(id=article.id)[:3]
    # Récupérer les commentaires approuvés
    comments = article.comments.filter(is_approved=True).order_by('-created_at')
    
    if request.method == 'POST':
        # Traitement du formulaire de commentaire
        author = request.POST.get('author')
        content = request.POST.get('content')
        if author and content:
            Comment.objects.create(
                article=article,
                author=author,
                content=content
                # is_approved=False par défaut (modération)
            )
        return redirect('detail', id_article=article.id)
    
    return render(request, 'detail.html', {
        'article': article,
        'related_articles': related_articles,
        'comments': comments,
    })

def search(request):
    query = request.GET.get('q')
    if query:
        articles = Article.objects.filter(
            models.Q(title__icontains=query) | models.Q(desc__icontains=query)
        ).distinct()
    else:
        articles = Article.objects.none()
    
    return render(request, 'search.html', {
        'articles': articles,
        'query': query
    })
