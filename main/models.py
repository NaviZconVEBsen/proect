from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

class User(AbstractUser):
    username = models.CharField(max_length=150, unique=True)
    phone = models.CharField(max_length=15, blank=True)


class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Texnika(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, max_length=255, verbose_name="slug (URL)", blank=True, null=True)
    price = models.IntegerField()
    description = models.TextField()
    count = models.IntegerField()
    brand = models.CharField(max_length=100)
    sale = models.IntegerField(default=0)
    reting = models.FloatField(default=5)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    info = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        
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
        try:
            if self.texnika and hasattr(self.texnika, 'name'):
                return f"{self.texnika.name} rasmi"
        except Exception:
            pass
        return f"Rasm #{self.pk}"


    

class Comment(models.Model):
    text = models.TextField(max_length=500)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user')
    texnika = models.ForeignKey(Texnika, on_delete=models.CASCADE, related_name='comment_list')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.texnika.name