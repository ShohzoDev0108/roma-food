from django.db import models
from django.utils.translation import get_language


class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name="Nomi (o'zbekcha)")
    name_ru = models.CharField(max_length=50, blank=True, verbose_name="Nomi (ruscha)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")
    icon = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Ikonka")

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['order']

    def __str__(self):
        return self.name

    def get_name(self):
        if get_language() == 'ru' and self.name_ru:
            return self.name_ru
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name="Kategoriya"
    )
    name = models.CharField(max_length=100, verbose_name="Nomi (o'zbekcha)")
    name_ru = models.CharField(max_length=100, blank=True, verbose_name="Nomi (ruscha)")
    description = models.CharField(max_length=200, blank=True, verbose_name="Tavsif (o'zbekcha)")
    description_ru = models.CharField(max_length=200, blank=True, verbose_name="Tavsif (ruscha)")
    price = models.PositiveIntegerField(verbose_name="Narxi (so'm)")
    old_price = models.PositiveIntegerField(
        null=True, blank=True,
        verbose_name="Eski narxi (chegirma bo'lsa)",
        help_text="Agar mahsulotga chegirma bo'lsa, eski narxni shu yerga kiriting. Bo'sh qoldirsangiz chegirma ko'rsatilmaydi."
    )
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.name} — {self.price} so'm"

    def get_name(self):
        if get_language() == 'ru' and self.name_ru:
            return self.name_ru
        return self.name

    def get_description(self):
        if get_language() == 'ru' and self.description_ru:
            return self.description_ru
        return self.description

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round((1 - self.price / self.old_price) * 100)
        return None

    @property
    def has_variants(self):
        return self.variants.exists()


class ProductVariant(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name='variants', verbose_name="Mahsulot"
    )
    label = models.CharField(
        max_length=50, verbose_name="Nomi",
        help_text="Masalan: Kichik, O'rta, Katta yoki Dona, Porsiya"
    )
    label_ru = models.CharField(max_length=50, blank=True, verbose_name="Nomi (ruscha)")
    price = models.PositiveIntegerField(verbose_name="Narxi (so'm)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Mahsulot varianti"
        verbose_name_plural = "Mahsulot variantlari"
        ordering = ['order']

    def __str__(self):
        return f"{self.product.name} — {self.label} ({self.price} so'm)"

    def get_label(self):
        if get_language() == 'ru' and self.label_ru:
            return self.label_ru
        return self.label


class RestaurantSettings(models.Model):
    about_us = models.TextField(verbose_name="Biz haqimizda (o'zbekcha)")
    about_us_ru = models.TextField(blank=True, verbose_name="Biz haqimizda (ruscha)")
    working_hours = models.CharField(max_length=100, verbose_name="Ish vaqti (o'zbekcha)")
    working_hours_ru = models.CharField(max_length=100, blank=True, verbose_name="Ish vaqti (ruscha)")
    address = models.CharField(max_length=200, verbose_name="Manzil (o'zbekcha)")
    address_ru = models.CharField(max_length=200, blank=True, verbose_name="Manzil (ruscha)")
    phone = models.CharField(
        max_length=30, verbose_name="Telefon raqami",
        help_text="Masalan: +998901234567"
    )
    instagram_url = models.URLField(blank=True, verbose_name="Instagram havolasi")
    telegram_url = models.URLField(blank=True, verbose_name="Telegram havolasi")
    yandex_eats_url = models.URLField(blank=True, verbose_name="Yandex Eats havolasi")
    google_maps_url = models.URLField(
        blank=True, verbose_name="Google Maps havolasi",
        help_text=(
            "Google Maps'da restoran joylashgan nuqtani belgilab, "
            "'Ulashish' tugmasi orqali havolani shu yerga joylashtiring"
        )
    )

    class Meta:
        verbose_name = "Restoran sozlamalari"
        verbose_name_plural = "Restoran sozlamalari"

    def __str__(self):
        return "Restoran sozlamalari"

    def get_about_us(self):
        if get_language() == 'ru' and self.about_us_ru:
            return self.about_us_ru
        return self.about_us

    def get_working_hours(self):
        if get_language() == 'ru' and self.working_hours_ru:
            return self.working_hours_ru
        return self.working_hours

    def get_address(self):
        if get_language() == 'ru' and self.address_ru:
            return self.address_ru
        return self.address


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('completed', 'Bajarilgan'),
    ]

    table_number = models.PositiveIntegerField(
        null=True, blank=True, verbose_name="Stol raqami"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holati"
    )

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']

    def __str__(self):
        return f"Buyurtma #{self.id} — stol {self.table_number}"

    @property
    def total_price(self):
        return sum(item.price_at_order * item.quantity for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name='items', verbose_name="Buyurtma"
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, verbose_name="Mahsulot"
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name="Miqdori")
    price_at_order = models.PositiveIntegerField(verbose_name="Buyurtma vaqtidagi narx")

    class Meta:
        verbose_name = "Buyurtma mahsuloti"
        verbose_name_plural = "Buyurtma mahsulotlari"

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"
