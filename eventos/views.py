from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from eventos.models import Event, Author
from eventos.forms import EventModelForm, TicketFormSet
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.db import transaction
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# Create your views here.
class TicketFormSetMixin:
    def get_formset(self):
        if self.request.method == "POST":
            return TicketFormSet(self.request.POST, instance=self.object)
        return TicketFormSet(instance=self.object)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.method == "POST":
            context["formset"] = TicketFormSet(self.request.POST)
        else:
            context["formset"] = TicketFormSet()
            return context
    def form_valid(self, form):
        formset = TicketFormSet(self.request.POST)
        if not formset.is_valid():
            return self.form_invalid(form)
        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
        return redirect(self.get_success_url())

class AuthorRequiredMixin(UserPassesTestMixin):
        def test_func(self):
            event = self.get_object()
            return (
                event.author is not None
                and event.author.name == self.request.user.username
            )

class EventListView(ListView):
    model = Event
    template_name = 'events/index.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.filter(
            date__gte=timezone.localdate()
        ).order_by("date")

class EventDetailView(LoginRequiredMixin, AuthorRequiredMixin, DetailView):
    model = Event
    template_name = "events/event_detail.html"
    context_object_name = "event"

class EventCreateView(LoginRequiredMixin, TicketFormSetMixin, CreateView):
    model = Event
    form_class = EventModelForm
    template_name = "events/event_form.html"

    def form_valid(self, form):
        author, created = Author.objects.get_or_create(
            name=self.request.user.username
        )

        form.instance.author = author

        return super().form_valid(form)
    def get_success_url(self):
        return reverse(
            "events:detail",
            kwargs={"pk": self.object.pk}
        )

class EventUpdateView(TicketFormSetMixin, UpdateView):
    model = Event
    form_class = EventModelForm
    template_name = 'events/event_form.html'
    success_url = reverse_lazy('events:index')

class EventDeleteView(DeleteView):
    model = Event
    template_name = 'events/event_confirm_delete.html'
    success_url = reverse_lazy('events:index')