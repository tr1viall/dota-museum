from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('heroes/', views.HeroListView.as_view(), name='hero_list'),
    path('heroes/<int:pk>/', views.HeroDetailView.as_view(), name='hero_detail'),
    path('items/', views.ItemListView.as_view(), name='item_list'),
    path('items/<int:pk>/', views.ItemDetailView.as_view(), name='item_detail'),
    path('events/', views.EventListView.as_view(), name='event_list'),
    path('events/<int:pk>/', views.EventDetailView.as_view(), name='event_detail'),
    path('events/<int:pk>/register/', views.event_register, name='event_register'),
    path('events/<int:pk>/unregister/', views.event_unregister, name='event_unregister'),
    path('exhibits/', views.ExhibitListView.as_view(), name='exhibit_list'),
    path('exhibits/<int:pk>/', views.ExhibitDetailView.as_view(), name='exhibit_detail'),
    path('about/', views.about, name='about'),
]