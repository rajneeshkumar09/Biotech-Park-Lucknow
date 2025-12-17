from django.urls import path
from mainapp import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('adlogin/', views.adlogin, name='adlogin'),
    path('logout/', views.logout, name='logout'),
    path('register/', views.register, name='register'),
    path('stlogin/', views.stlogin, name='stlogin'),
    path('pnf/', views.pnf, name='pnf'),
    path('upskilldev/', views.upskilldev, name='upskilldev'),
    path('whybpark/', views.whybpark, name="whybpark"),
    path('vocation/', views.vocation, name="vocation"),
    path('certificate/', views.certificate, name="certificate"),
    path('sdTrain/', views.sdTrain, name="sdTrain"),
    path('parkLabs/', views.parkLabs, name="parkLabs"),
    path('fservice/', views.fservice, name="fservice"),
    path('organization/', views.organization, name="organization"),
    path('location/', views.location, name="location"),
    path('certification/', views.certification, name="certification"),
    path('collabroate/', views.collabroate, name="collabroate"),
    path('outreach/', views.outreach, name="outreach"),
    path('ceo/', views.ceo, name="ceo"),
    path('distmember/', views.distmember, name="distmember"),
    path('scientificstaff/', views.scientificstaff, name="scientificstaff"),
    path('administrator/', views.administrator, name="administrator"),
    path('knowledgenetwork/', views.knowledgenetwork, name="knowledgenetwork"),
]