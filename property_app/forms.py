from django import forms
from .models import Property, Application

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ['title', 'description', 'price', 'address', 'image', 'property_type']
