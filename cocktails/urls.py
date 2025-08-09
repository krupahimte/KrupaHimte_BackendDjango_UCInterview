from django.urls import path
from . import views

urlpatterns = [
    path('', views.sc, name='sc'),
    path('cocktail/<str:cocktail_id>/', views.cd, name='cd'),
    
]
            