from django.urls import path, include
from myApp import views

urlpatterns = [
    path('', views.adhome, name="adhome"),
    path('adstudy/', views.adstudy, name="adstudy"),
    path('editstudy/<id>', views.editstudy, name="editstudy"),
    path('trashstudy/<id>', views.trashstudy, name="trashstudy"),
    path('adbranch/', views.adbranch, name="adbranch"),
    path('editbranch/<id>', views.editbranch, name='editbranch'),
    path('trashbranch/<id>', views.trashbranch, name='trashbranch'),
    path('adcourse/', views.adcourse, name="adcourse"),
    path('editcourse/<id>', views.editcourse, name='editcourse'),
    path('trashcourse/<id>', views.trashcourse, name='trashcourse'),
    path('adnews/', views.adnews, name="adnews"),
    path('editnews/<id>', views.editnews, name='editnews'),
    path('trashnews/<id>', views.trashnews, name='trashnews'),
    path('adsession/', views.adsession, name="adsession"),
    path('editsession/<id>', views.editsession, name="editsession"),
    path('trashsession/<id>', views.trashsession, name="trashsession"),
    path('adstudent/', views.adstudent, name="adstudent"),
    path('adviewstudy/', views.adviewstudy, name="adviewstudy"),
]