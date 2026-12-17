from django.forms import ModelForm, DateInput, inlineformset_factory
from .models import Event, Ticket

class EventModelForm(ModelForm):
    class Meta:
        model = Event
        fields = ["title", "date", "capacity", "is_online", "link", "banner"]
        widgets = { "date": DateInput(attrs={"type": "date"}, format="%Y-%m-%d")} #estudar pois nao esta claro na doc

        def clean_title(self): #gravar pois nao achei na doc
            title = self.cleaned_data.get("title", "")
            return title.strip()

        def clean(self):
            cleaned_data = super().clean()
            is_online = cleaned_data.get("is_online")
            link = cleaned_data.get("link")

            if is_online and not link:
                self.add_error("is_online", "O campo está marcado")
                self.add_error("link", "O link está vazio.")

TicketFormSet = inlineformset_factory(Event, Ticket, fields=["name", "price"], extra=1, min_num=1, validate_min=True, can_delete=True)
