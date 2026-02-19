from django.db import models

class Tables(models.Model):
    name = models.CharField(max_length=120, unique=True)
    capacity = models.IntegerField(null=False)
    is_avalible = models.BooleanField(null=False, default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Orders(models.Model):
    table = models.ForeignKey(Tables, on_delete=models.PROTECT, related_name="orders")
    items_summary = models.CharField(max_length=120, null=False)
    total = models.DecimalField( max_digits=10, decimal_places=2, default=0)
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        IN_PROGRESS = "in_progress", "In progress"
        SERVED = "served", "Served"
        PAID = "paid", "Paid"
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.IN_PROGRESS)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.table.name} {self.items_summary} ({self.total})"