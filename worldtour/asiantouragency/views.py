from django.shortcuts import render 
from .models import Tour
# Create your views here.

def index(request):
    tour = Tour.objects.all()
    context = {'tours': tour}
    return render(request, 'tour/index.html', context)