from django import forms
from .models import DailyDraft

class BlogForm(forms.ModelForm):
    class Meta: 
        model = DailyDraft
        fields = ['title','subtitle','author', 'cotent', 'image']
        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'subtitle':forms.TextInput(attrs={'class':'form-control'}),
            'author':forms.TextInput(attrs={'class':'form-control'}),
            'cotent':forms.Textarea(attrs={'class':'form-control','rows':'4'}),
            'image':forms.ClearableFileInput(attrs={'class':'form-control'}),
        }
