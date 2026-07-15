TRANSLATIONS = {
    'uz': {
        'welcome': 'Xush kelibsiz',
        'hero_title_line1': 'Biz bilan',
        'hero_title_line2': 'mazaliroq',
        'view_menu': "Menyuni ko'rish",
        'all_category': 'Hammasi',
        'add_to_cart': "Savatga qo'shish",
        'cart_title': 'Savat',
        'final_total': 'Yakuniy hisob',
        'empty_cart': "Savat hozircha bo'sh",
        'order_now': 'Buyurtma bering',
        'delivery_service': 'Yetkazib berish xizmati',
        'about_us': 'Biz haqimizda',
        'working_hours': 'Ish vaqti',
        'address': 'Manzil',
        'phone': 'Telefon',
        'social': 'Ijtimoiy tarmoqlar',
        'unavailable': 'Mavjud emas',
        'items_word': 'ta mahsulot',
        'currency': "so'm",
        'per_unit': 'dona',
        'about_us_placeholder': (
            "Bu yerga restoran haqida qisqacha tarix va tavsif yoziladi — masalan "
            "qachon ochilgan, qanday taomlarga ixtisoslashgan, nima uni "
            "boshqalardan ajratib turadi."
        ),
        'address_placeholder': 'Restoran manzilini shu yerga kiriting',
        'working_hours_value': 'Har kuni: 09:00 — 23:00',
        'delivery_button': 'Yandex Eats orqali buyurtma bering',
    },
    'ru': {
        'welcome': 'Добро пожаловать',
        'hero_title_line1': 'Вкуснее',
        'hero_title_line2': 'с нами',
        'view_menu': 'Смотреть меню',
        'all_category': 'Все',
        'add_to_cart': 'Добавить в корзину',
        'cart_title': 'Корзина',
        'final_total': 'Итоговая сумма',
        'empty_cart': 'Корзина пока пуста',
        'order_now': 'Заказать',
        'delivery_service': 'Служба доставки',
        'about_us': 'О нас',
        'working_hours': 'Часы работы',
        'address': 'Адрес',
        'phone': 'Телефон',
        'social': 'Соцсети',
        'unavailable': 'Нет в наличии',
        'items_word': 'товар(ов)',
        'currency': 'сум',
        'per_unit': 'шт.',
        'about_us_placeholder': (
            'Здесь будет краткая история и описание ресторана — например, когда '
            'открылся, на каких блюдах специализируется, что отличает от других.'
        ),
        'address_placeholder': 'Укажите здесь адрес ресторана',
        'working_hours_value': 'Ежедневно: 09:00 — 23:00',
        'delivery_button': 'Заказать через Yandex Eats',
    },
}


def get_translations(lang_code):
    return TRANSLATIONS.get(lang_code, TRANSLATIONS['uz'])