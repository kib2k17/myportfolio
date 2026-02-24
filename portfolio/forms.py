from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'peer w-full bg-transparent border-b-2 border-gray-600 text-white py-3 px-1 focus:border-cyan-400 focus:outline-none transition-colors duration-300',
                'placeholder': ' ',
                'id': 'contact-name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'peer w-full bg-transparent border-b-2 border-gray-600 text-white py-3 px-1 focus:border-cyan-400 focus:outline-none transition-colors duration-300',
                'placeholder': ' ',
                'id': 'contact-email',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'peer w-full bg-transparent border-b-2 border-gray-600 text-white py-3 px-1 focus:border-cyan-400 focus:outline-none transition-colors duration-300',
                'placeholder': ' ',
                'id': 'contact-subject',
            }),
            'message': forms.Textarea(attrs={
                'class': 'peer w-full bg-transparent border-b-2 border-gray-600 text-white py-3 px-1 focus:border-cyan-400 focus:outline-none transition-colors duration-300 resize-none',
                'placeholder': ' ',
                'rows': 4,
                'id': 'contact-message',
            }),
        }
