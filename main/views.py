from django.shortcuts import render

from django.shortcuts import render, get_object_or_404
from .models import Texnika, Category, Comment

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages

from django.contrib.auth.models import User


def texnika_list(request):
    texnikalar = Texnika.objects.filter(is_active=True).prefetch_related('image_list')
    kategoriyalar = Category.objects.filter(parent=None) # Asosiy kategoriyalar
    
    context = {
        'texnikalar': texnikalar,
        'kategoriyalar': kategoriyalar
    }
    return render(request, 'texnika_list.html', context)

def texnika_detail(request, slug):
    texnika = get_object_or_404(Texnika, slug=slug, is_active=True)
    rasmlar = texnika.image_list.all()
    izohlar = texnika.comment_list.all().select_related('author')
    
    context = {
        'texnika': texnika,
        'rasmlar': rasmlar,
        'izohlar': izohlar
    }
    return render(request, 'texnika_detail.html', context)


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        # Djangoga settings.py dagi faol foydalanuvchi modelini olishni aytadi
        from django.contrib.auth import get_user_model
        model = get_user_model()
        fields = UserCreationForm.Meta.fields


from .forms import CustomUserCreationForm


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST) 
        if form.is_valid():
            form.save()

    else:
        form = CustomUserCreationForm()
        
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Xush kelibsiz, {username}!")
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



def texnika_detail(request, slug):
    texnika = get_object_or_404(Texnika, slug=slug)
    
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login') 
            
        comment_text = request.POST.get('text')
        if comment_text:
            Comment.objects.create(
                texnika=texnika,
                author=request.user,
                text=comment_text
                
            )
            return redirect('texnika_detail', slug=texnika.slug)

    comments_l = texnika.comment_list.all() 
    rasmlar = texnika.image_list.all()    

    context = {
        'texnika': texnika,
        'comments': comments_l,
        'rasmlar': rasmlar,
    }
    return render(request, 'texnika_detail.html', context)

