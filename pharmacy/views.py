from django.shortcuts import render
from .models import Medicine

def home(request):
    # Беремо всі ліки з бази даних
    medicines = Medicine.objects.all()
    # Передаємо їх у HTML-шаблон
    return render(request, 'index.html', {'medicines': medicines})