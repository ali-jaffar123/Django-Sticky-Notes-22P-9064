from django import forms
from .models import Note

# ModelForm use kar rahe hain taake database fields automatically connect ho jayen
class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        # User ko sirf ye teen fields nazar ayengi
        fields = ['title', 'content', 'color']
        # Styling ke liye widgets add kiye ja sakte hain
        widgets = {
            'color': forms.TextInput(attrs={'type': 'color'}),
        }