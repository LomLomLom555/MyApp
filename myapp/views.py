from django.shortcuts import render

def home(request):
    return render(request,'confectionery/home.html')