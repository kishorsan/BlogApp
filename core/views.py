from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    # return HttpResponse("<h1>Sample Response from django!</h1>")
    return render(request, "core\home.html")
