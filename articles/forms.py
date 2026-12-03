
from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Введите заголовок'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Введите текст статьи',
                'rows': 8
            }),
        }
