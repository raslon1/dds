from django.db import models

class Status(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return str(self.name)
    
    class Meta:
        verbose_name_plural = "Statuses"

class Type(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return str(self.name)

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    types = models.ManyToManyField(Type, related_name='categories')
    
    def __str__(self):
        return str(self.name)

class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    
    def __str__(self):
        return str(f"{self.category.name} - {self.name}")
    
    class Meta:
        unique_together = ('name', 'category')

class CashFlow(models.Model):
    TRANSACTION_TYPES = [
        ('Пополнение', 'Пополнение'),
        ('Списание', 'Списание'),
    ]
    
    date = models.DateTimeField(auto_now_add=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    comment = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return str(f"CashFlow - {self.amount}")
    
    class Meta:
        verbose_name = "Cash Flow"
        verbose_name_plural = "Cash Flows"