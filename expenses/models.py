from django.db import models


class Category(models.Model):
    # kategoriya nomi masalan Oziq-ovqat, Transport
    nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi


class Expense(models.Model):
    kategoriya = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,  # kategoriya ochirilsa xarajatlar ham ochiladi
        related_name='expenses'
    )
    summa = models.DecimalField(max_digits=12, decimal_places=2)
    izoh = models.TextField(blank=True, default='')
    xarajat_sanasi = models.DateField()

    def __str__(self):
        return f"{self.kategoriya.nomi} - {self.summa}"
