from django import forms
from .models import Pin, Category


class PinForm(forms.ModelForm):
    class Meta:
        model = Pin
        fields = ['title', 'description', 'media_type', 'image', 'category']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Сортируем категории по имени
        self.fields['category'].queryset = Category.objects.all().order_by('name')
        # Делаем поле image обязательным только для типа 'image' (проверку сделаем во view)