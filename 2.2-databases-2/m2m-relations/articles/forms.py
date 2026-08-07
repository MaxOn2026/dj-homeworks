from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet


class ScopeFormSet(BaseInlineFormSet):

    def clean(self):
        super().clean()

        scopes = self.get_queryset()
        main_count = scopes.filter(is_main=True).count()

        if main_count == 0:
            raise ValidationError('Необходимо указать основной раздел')

        if main_count > 1:
            raise ValidationError('Можно указать только один основной раздел')

        return scopes
