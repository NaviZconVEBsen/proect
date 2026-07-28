from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify


class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.username


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, null=True, blank=True)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='children'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Texnika(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, max_length=200, verbose_name="slug (URL)", blank=True)
    price = models.PositiveIntegerField(validators=[MinValueValidator(0)])
    description = models.TextField()
    count = models.PositiveIntegerField(default=0)
    brand = models.CharField(max_length=100)
    sale = models.PositiveIntegerField(
        default=0, 
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Chegirma foizi (0-100)"
    )
    rating = models.FloatField(
        default=5.0, 
        validators=[MinValueValidator(0.0), MaxValueValidator(5.0)]
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    info = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Texnika"
        verbose_name_plural = "Texnikalar"

    def save(self, *args, **kwargs):
        # Slug avtomatik va unikal generatsiya qilish
        if not self.slug:
            base_slug = slugify(self.name)
            if not base_slug:  # Agar nom kirillcha bo'lsa
                base_slug = f"product-{self.pk or 'new'}"
            
            slug = base_slug
            counter = 1
            while Texnika.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class TexnikaImage(models.Model):
    image = models.ImageField(upload_to='product_images/')
    texnika = models.ForeignKey(Texnika, on_delete=models.CASCADE, related_name='image_list')
    order = models.PositiveIntegerField(default=0, help_text="Rasmlarning ko'rinish tartibi")

    class Meta:
        ordering = ['order']
        verbose_name = "Texnika rasmi"
        verbose_name_plural = "Texnika rasmlari"

    def __str__(self):
        if self.texnika and hasattr(self.texnika, 'name'):
            return f"{self.texnika.name} rasmi"
        return f"Rasm #{self.pk}"


class Comment(models.Model):
    text = models.TextField(max_length=500)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    texnika = models.ForeignKey(Texnika, on_delete=models.CASCADE, related_name='comment_list')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"

    def __str__(self):
        return f"{self.author.username} - {self.texnika.name}"