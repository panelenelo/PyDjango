from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def dumi(request):
    content = "dumi page"
    return HttpResponse(content)

def testpage(request):
    testpage = "demoapp/testpage.html"
    return render(request, testpage)

def index(request):
    content = "index view of demoapp"
    return HttpResponse(content)


