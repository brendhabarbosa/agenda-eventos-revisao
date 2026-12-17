from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, FileExtensionValidator
from .validators import validate_future_date, validate_file_size

class Author(models.Model):
    name = models.CharField("autor", max_length=100)
# Create your models here.
class Event(models.Model):
    title = models.CharField("título", max_length=200, validators=[MinLengthValidator(5, message="A data do evento não pode ser uma data passada.")])
    date = models.DateField("data", validators=[validate_future_date])
    capacity = models.PositiveIntegerField("capacidade", validators=[MinValueValidator(1, message="A capacidade mínima é 1."),MaxValueValidator(500, message="A capacidade máxima é 500.")])
    is_online = models.BooleanField("online", default=False)
    link = models.URLField("link", blank=True)
    banner = models.ImageField("banner", upload_to='eventos/', blank=True, validators = [validate_file_size, FileExtensionValidator(["jpg", "jpeg", "png"])])
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True, blank=True, related_name="eventos")
    def __str__(self):
        return self.title

class Ticket(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2,  validators=[MinValueValidator(0)])
    event = models.ForeignKey(Event, on_delete=models.PROTECT)
