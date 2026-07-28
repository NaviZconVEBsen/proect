from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Category, Texnika, TexnikaImage, Comment, User


# 1. Texnika rasmlarini alohida emas, bevosita Texnika sahifasining o'zida yuklash uchun Inline
class TexnikaImageInline(admin.TabularInline):
    model = TexnikaImage
    extra = 1  # Qo'shimcha bo'sh rasm yuklash katakchasi soni


# 2. Kategoriya admin sozlamalari
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')      # Admin ro'yxatida ko'rinadigan ustunlar
    list_display_links = ('id', 'name')         # Tahrirlash uchun ustun havolalari
    search_fields = ('name',)                   # Qidiruv paneli
    prepopulated_fields = {'slug': ('name',)}   # Nomi yozilishi bilan 'slug' avtomatik to'ladi


# 3. Texnika (Mahsulot) admin sozlamalari
@admin.register(Texnika)
class TexnikaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'created_at') # Kerakli maydonlar ustuni
    list_filter = ('category', 'created_at')                        # O'ng tarafdagi saralash filterlari
    search_fields = ('name', 'description')                         # Qidiruv
    inlines = [TexnikaImageInline]                                  # Rasmlarni ushbu sahifaning o'zida boshqarish
    
    # Agar Texnika modelida ham 'slug' bo'lsa, quyidagi qatorni izohdan chiqaring:
    # prepopulated_fields = {'slug': ('name',)}


# 4. Izohlar (Comment) admin sozlamalari
# @admin.register(Comment)
# class CommentAdmin(admin.ModelAdmin):
#     list_display = ('id', 'user', 'texnika', 'created_at')
#     list_filter = ('created_at',)
#     search_fields = ('text', 'user__username')


# 5. Rasmlarni alohida ro'yxat shaklida ham ko'rish uchun
@admin.register(TexnikaImage)
class TexnikaImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'texnika', 'image')


# 6. Custom User (Foydalanuvchi) admin sozlamalari
@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    pass  