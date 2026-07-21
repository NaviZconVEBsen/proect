from django.contrib import admin

from .models import (Category, Texnika, TexnikaImage, Comment, User)

admin.site.register(Category)
admin.site.register(Texnika)
admin.site.register(TexnikaImage)
admin.site.register(Comment)
admin.site.register(User)

# hamma modellar class orqali register qilinishi kk