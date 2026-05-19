from django.db import models


class Food(models.Model):
    CATEGORY_CHOICE=[
        ('pizza', 'Pizza'),
        ('burger', 'Burger'),
        ('shawarma', 'Shawarma'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICE)
    description = models.TextField()
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name