from django import forms
from .models import Product, ProductImage, Category
from .models import ProductVariant
from .models import Review
import json

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'category', 'name', 'short_description', 'description',
            'price', 'compare_price', 'thumbnail', 'status', 'is_featured'
        ]
        widgets = {
            'thumbnail': forms.URLInput(attrs={
                'placeholder': 'Paste image URL here (https://...)',
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'
            }),
            'description': forms.Textarea(attrs={'rows': 5}),
            'short_description': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(is_active=True)
        for field in self.fields.values():
            if not isinstance(field.widget, (forms.FileInput, forms.CheckboxInput, forms.Select)):
                field.widget.attrs['class'] = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs['class'] = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ['image', 'alt_text']
        
        
class ProductVariantForm(forms.ModelForm):
    # Attributes as simple fields
    size = forms.CharField(max_length=50, required=False, help_text="e.g. S, M, L, XL")
    color = forms.CharField(max_length=50, required=False, help_text="e.g. Red, Blue, Black")
    
    class Meta:
        model = ProductVariant
        fields = ['sku', 'price', 'stock', 'image', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, (forms.FileInput, forms.CheckboxInput)):
                field.widget.attrs['class'] = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'
        
        # Pre-fill size and color if editing
        if self.instance and self.instance.pk and self.instance.attributes:
            self.fields['size'].initial = self.instance.attributes.get('size', '')
            self.fields['color'].initial = self.instance.attributes.get('color', '')

    def save(self, commit=True):
        instance = super().save(commit=False)
        # Build attributes JSON
        attributes = {}
        if self.cleaned_data.get('size'):
            attributes['size'] = self.cleaned_data['size']
        if self.cleaned_data.get('color'):
            attributes['color'] = self.cleaned_data['color']
        instance.attributes = attributes
        if commit:
            instance.save()
        return instance    
    
    


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'title', 'comment']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f'{i} ★') for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your review...'}),
            'title': forms.TextInput(attrs={'placeholder': 'Review title (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['comment'].widget.attrs['class'] = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'
        self.fields['title'].widget.attrs['class'] = 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gray-900'       