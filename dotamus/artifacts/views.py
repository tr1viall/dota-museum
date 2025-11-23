from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Artifact

class ArtifactListView(ListView):
    model = Artifact
    template_name = 'artifacts/artifact_list.html'
    context_object_name = 'artifacts'
    paginate_by = 8

class ArtifactDetailView(DetailView):
    model = Artifact
    template_name = 'artifacts/artifact_detail.html'
    context_object_name = 'artifact'