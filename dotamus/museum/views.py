from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Hero, Item, Event, Exhibit, EventParticipation

def home(request):
    featured_heroes = Hero.objects.all()[:3]
    featured_items = Item.objects.all()[:3]
    active_events = Event.objects.filter(is_active=True, date__gte=timezone.now())[:2]
    featured_exhibits = Exhibit.objects.filter(is_featured=True)[:4]
    
    context = {
        'featured_heroes': featured_heroes,
        'featured_items': featured_items,
        'active_events': active_events,
        'featured_exhibits': featured_exhibits,
    }
    return render(request, 'museum/home.html', context)

class HeroListView(ListView):
    model = Hero
    template_name = 'museum/hero_list.html'
    context_object_name = 'heroes'
    paginate_by = 9

class HeroDetailView(DetailView):
    model = Hero
    template_name = 'museum/hero_detail.html'
    context_object_name = 'hero'

class ItemListView(ListView):
    model = Item
    template_name = 'museum/item_list.html'
    context_object_name = 'items'
    paginate_by = 12

class ItemDetailView(DetailView):
    model = Item
    template_name = 'museum/item_detail.html'
    context_object_name = 'item'

class EventListView(ListView):
    model = Event
    template_name = 'museum/event_list.html'
    context_object_name = 'events'
    ordering = ['-date']

class EventDetailView(DetailView):
    model = Event
    template_name = 'museum/event_detail.html'
    context_object_name = 'event'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event = self.object
        context['participants'] = event.eventparticipation_set.select_related('user__profile')
        context['is_participant'] = False
        if self.request.user.is_authenticated:
            context['is_participant'] = event.participants.filter(id=self.request.user.id).exists()
        return context

@login_required
def event_register(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    if event.participants.filter(id=request.user.id).exists():
        messages.warning(request, 'Вы уже зарегистрированы на это событие!')
        return redirect('event_detail', pk=pk)
    
    if event.max_participants > 0 and event.participants.count() >= event.max_participants:
        messages.error(request, 'К сожалению, все места на это событие уже заняты!')
        return redirect('event_detail', pk=pk)
    
    if event.date < timezone.now():
        messages.error(request, 'Это событие уже прошло!')
        return redirect('event_detail', pk=pk)
    
    EventParticipation.objects.create(user=request.user, event=event)
    messages.success(request, f'Вы успешно зарегистрировались на событие "{event.title}"!')
    return redirect('event_detail', pk=pk)

@login_required
def event_unregister(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    participation = EventParticipation.objects.filter(user=request.user, event=event).first()
    if participation:
        participation.delete()
        messages.success(request, f'Вы отменили регистрацию на событие "{event.title}"!')
    else:
        messages.warning(request, 'Вы не были зарегистрированы на это событие!')
    
    return redirect('event_detail', pk=pk)

class ExhibitListView(ListView):
    model = Exhibit
    template_name = 'museum/exhibit_list.html'
    context_object_name = 'exhibits'
    paginate_by = 8

class ExhibitDetailView(DetailView):
    model = Exhibit
    template_name = 'museum/exhibit_detail.html'
    context_object_name = 'exhibit'

def about(request):
    return render(request, 'museum/about.html')