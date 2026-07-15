from django.shortcuts import render, redirect
from .models import Category


def home(request):
    categories = Category.objects.prefetch_related('products').all()
    return render(request, 'restaurant/home.html', {'categories': categories})


def set_language(request, lang_code):
    if lang_code in ['uz', 'ru']:
        request.session['language'] = lang_code

    next_url = request.META.get('HTTP_REFERER', '/')
    return redirect(next_url)
