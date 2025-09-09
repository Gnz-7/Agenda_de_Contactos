from django.forms import ModelForm
from django import forms
from .models import Contacto

class ContactoForm(ModelForm):
    
    class Meta:
        
        model = Contacto
        fields = '__all__'
        
    nombre = forms.CharField()