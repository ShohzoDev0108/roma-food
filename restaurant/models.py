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

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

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
