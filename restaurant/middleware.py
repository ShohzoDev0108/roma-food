from django.utils import translation


class SessionLanguageMiddleware:
    """
    Foydalanuvchi sessiyasida saqlangan tilni (uz/ru) har bir so'rovda
    faollashtiradi. Bu orqali models.py ichidagi get_language() chaqiruvi
    to'g'ri tilni qaytaradi.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        lang = request.session.get('language', 'uz')
        translation.activate(lang)
        request.LANGUAGE_CODE = lang

        response = self.get_response(request)

        translation.deactivate()
        return response