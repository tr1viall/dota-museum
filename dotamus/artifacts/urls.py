from django.urls import path
from . import views

urlpatterns = [
    path('', views.ArtifactListView.as_view(), name='artifact_list'),
    path('<int:pk>/', views.ArtifactDetailView.as_view(), name='artifact_detail'),
]