from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    if value < timezone.now().date():
        raise ValidationError("%(value)s não é válido. A data do evento não pode ser uma data passada.", params={"value": value},)

def validate_file_size(file):
    limite_mb = 2
    if file.size > limite_mb * 1024 * 1024:
        raise ValidationError(f"O arquivo deve ter no máximo {limite_mb} MB.")