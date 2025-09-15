from django.db import models

class Product(models.Model):
    sku=models.CharField(max_length=64,unique=True)
    name=models.CharField(max_length=255)
    category=models.CharField(max_length=255)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock_qty=models.IntegerField()
    status=models.CharField(max_length=50)

    class Meta:
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['price']),
            models.Index(fields=['status']),
            models.Index(fields=['name']),
            models.Index(fields=['sku']),
            models.Index(fields=['stock_qty']),
        ]

    def __str__(self):
        return f"{self.name} ({self.sku})"     #To display product attributes more readable in admin interface