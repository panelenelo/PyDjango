from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def dumi(request):
    return HttpResponse("dumi page")

#def testpage(request):
#    return HttpResponse(testpage.html)

def index(request):
    return HttpResponse("index view of demoapp")


