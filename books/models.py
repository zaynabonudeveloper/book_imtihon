from django.db import models

# Create your models here.

class Book(models.Model):
    GENRE_CHOICES=[
        ("fiction","Badiiy"),
        ("science","Ilmiy"),
        ("history","Tarix"),
        ("children","Bolalar uchun"),
        ("other","Boshqa"),
]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    isbn = models.CharField(max_length=13, unique=True)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES, default="other")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    pages = models.PositiveIntegerField()
    published_date = models.DateField()
    cover = models.ImageField(upload_to="covers/", blank=True, null=True)
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering=["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.author}"