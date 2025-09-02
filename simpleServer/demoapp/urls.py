from django.urls import path
from . import views

urlpatterns = [
        path('dumi', views.dumi, name='dumi'),
        #path('testpage', views.testpage, name='testpage'),
        path('', views.index, name='index'),
]

