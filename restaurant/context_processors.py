from .translations import get_translations


def language_context(request):
    lang = request.session.get('language', 'uz')
    return {
        't': get_translations(lang),
        'current_language': lang,
    }