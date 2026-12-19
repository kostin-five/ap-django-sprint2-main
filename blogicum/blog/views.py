"""Представления публикаций Блогикума."""

from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

INDEX_POSTS_LIMIT = 5


def published_posts():
    """Вернуть видимые публикации от новых к старым."""
    return Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    ).select_related('author', 'category', 'location').order_by(
        '-pub_date', '-pk',
    )


def index(request):
    """Показать пять последних публикаций."""
    return render(
        request,
        'blog/index.html',
        {'post_list': published_posts()[:INDEX_POSTS_LIMIT]},
    )


def post_detail(request, id):
    """Показать одну видимую публикацию."""
    post = get_object_or_404(published_posts(), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Показать все видимые публикации выбранной категории."""
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    post_list = published_posts().filter(category=category)
    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': post_list},
    )
