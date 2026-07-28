from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Q

from .models import Texnika, Category, Comment
from .forms import CustomUserCreationForm


def texnika_list(request):
    texnikalar = Texnika.objects.filter(is_active=True).prefetch_related('image_list')
    kategoriyalar = Category.objects.filter(parent=None)  # Asosiy kategoriyalar

    # Qidiruv mantig'i (?search=...)
    search_query = request.GET.get('search', '').strip()
    if search_query:
        texnikalar = texnikalar.filter(
            Q(name__icontains=search_query) | 
            Q(brand__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Kategoriya filtri (?category=slug)
    category_slug = request.GET.get('category', '').strip()
    if category_slug:
        texnikalar = texnikalar.filter(category__slug=category_slug)

    context = {
        'texnikalar': texnikalar,
        'kategoriyalar': kategoriyalar,
        'search_query': search_query,
        'selected_category': category_slug,
    }
    return render(request, 'texnika_list.html', context)


def texnika_detail(request, slug):
    texnika = get_object_or_404(Texnika, slug=slug, is_active=True)

    # Izoh yuborish mantig'i
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, "Izoh qoldirish uchun tizimga kiring.")
            return redirect('login')

        comment_text = request.POST.get('text', '').strip()
        if comment_text:
            Comment.objects.create(
                texnika=texnika,
                author=request.user,
                text=comment_text
            )
            messages.success(request, "Izohingiz muvaffaqiyatli qo'shildi!")
            return redirect('texnika_detail', slug=texnika.slug)
        else:
            messages.error(request, "Bo'sh izoh yuborish mumkin emas!")

    rasmlar = texnika.image_list.all()
    izohlar = texnika.comment_list.select_related('author').all()

    context = {
        'texnika': texnika,
        'rasmlar': rasmlar,
        'izohlar': izohlar,
        'comments': izohlar,  # Shablon mosligi uchun ikkala nom ham saqlandi
    }
    return render(request, 'texnika_detail.html', context)


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Ro'yxatdan o'tgach darhol login qilish
            messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz!")
            return redirect('texnika_list')
        else:
            messages.error(request, "Ro'yxatdan o'tishda xatolik yuz berdi. Ma'lumotlarni tekshiring.")
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('texnika_list')
        else:
            messages.error(request, "Foydalanuvchi nomi yoki parol xato!")
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Tizimdan chiqdingiz.")
    return redirect('texnika_list')