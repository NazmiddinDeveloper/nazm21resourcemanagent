from django.db import models
from django.utils import timezone

class Shift(models.Model):  # <--- models.Model ga o'zgartirildi
    # Uzum smenalari uchun
    SHIFT_TYPES = (
        ('day', 'Kunduzgi (Den)'),
        ('night', 'Tungi (Noch)'),
        ('off', 'Dam olish (Vixodnoy)'),
    )
    date = models.DateField(default=timezone.now, verbose_name="Sana")
    shift_type = models.CharField(max_length=10, choices=SHIFT_TYPES, verbose_name="Smena turi")

    def __str__(self):
        return f"{self.date} - {self.get_shift_type_display()}"

class Task(models.Model):
    # Ta'lim vazifalari uchun (School 21, Ingliz tili va b.)
    CATEGORY_CHOICES = (
        ('school21', 'School 21 (Hovuz)'),
        ('english', 'Ingliz tili'),
        ('uzum', 'Uzum Training'),
        ('other', 'Boshqa'),
    )
    title = models.CharField(max_length=200, verbose_name="Vazifa nomi")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='school21', verbose_name="Kategoriya")
    is_completed = models.BooleanField(default=False, verbose_name="Bajarildi")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
