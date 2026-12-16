from decimal import Decimal, InvalidOperation
from django.db import models


class FishingSpot(models.Model):
    STATUS_CHOICES = [
        ('great', 'Отличный клёв'),
        ('good', 'Хороший клёв'),
        ('weak', 'Слабый клёв'),
    ]

    name = models.CharField('Название водоёма', max_length=150)
    region = models.CharField('Область / Локация', max_length=120)
    distance_km = models.PositiveIntegerField('Расстояние (км)', default=15)
    fish_species = models.CharField('Виды рыб', max_length=200)
    bite_status = models.CharField(
        'Статус клёва', max_length=20, choices=STATUS_CHOICES, default='good'
    )
    record_weight_kg = models.DecimalField(
        'Рекордный вес (кг)', max_digits=6, decimal_places=2, default=Decimal('0.00')
    )

    def __str__(self):
        return f'{self.name} ({self.region})'


class CatchReport(models.Model):
    spot = models.ForeignKey(
        FishingSpot, on_delete=models.CASCADE, related_name='reports', verbose_name='Водоём'
    )
    author_name = models.CharField('Имя рыбака', max_length=100)
    fish_name = models.CharField('Рыба', max_length=100)
    weight_kg = models.DecimalField('Вес (кг)', max_digits=6, decimal_places=2)
    bait = models.CharField('Наживка', max_length=120, blank=True)
    comment = models.TextField('Отчёт')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        try:
            weight = Decimal(str(self.weight_kg).replace(',', '.').strip())
        except InvalidOperation:
            weight = Decimal('0.00')

        self.weight_kg = weight
        current_record = Decimal(str(self.spot.record_weight_kg))

        super().save(*args, **kwargs)

        if weight > current_record:
            self.spot.record_weight_kg = weight
        if weight >= Decimal('2.00'):
            self.spot.bite_status = 'great'
        self.spot.save()

    def __str__(self):
        return f'{self.author_name}: {self.fish_name} ({self.weight_kg} кг)'