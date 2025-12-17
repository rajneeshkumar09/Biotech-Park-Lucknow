from django.urls import path
from . import views

urlpatterns = [
    path('', views.sthome, name='sthome'),
    # path('stedithome/', views.stedithome, name='stedithome'),
    path('stnews/', views.stnews, name='stnews'),
    path('ststudy/', views.ststudy,name='ststudy'),
    path('stfeedback/', views.stfeedback, name='stfeedback'),
    path('stviewfeedback/', views.stviewfeedback, name='stviewfeedback'),
    path('sttrashfeedback/<id>', views.sttrashfeedback, name='sttrashfeedback'),
]
