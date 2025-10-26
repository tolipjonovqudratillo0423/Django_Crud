from django.shortcuts import render
from .models import Books_trader
# Create your views here.
def home_page(request):
    books = Books_trader.objects.all()
    return render(request,"core/index.html",{"books":books})
    return 
