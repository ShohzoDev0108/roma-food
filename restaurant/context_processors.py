from .translations import get_translations
from .models import RestaurantSettings


def language_context(request):
    lang = request.session.get('language', 'uz')
    return {
        't': get_translations(lang),
        'current_language': lang,
    }


def restaurant_settings(request):
    return {
        'settings': RestaurantSettings.objects.first(),
    }