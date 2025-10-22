from django import forms
from .models import ProductoGlobal, Inventario  # <-- IMPORTAR INVENTARIO

class ProductoForm(forms.ModelForm):
    class Meta:
        model = ProductoGlobal
        fields = ['isbn', 'nombre', 'idioma', 'precio_base_usd', 'tipo_producto', 'editorial_id', 'foto_producto']
        widgets = {
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'idioma': forms.TextInput(attrs={'class': 'form-control'}),
            'precio_base_usd': forms.NumberInput(attrs={'class': 'form-control'}),
            'tipo_producto': forms.TextInput(attrs={'class': 'form-control'}),
            'editorial_id': forms.NumberInput(attrs={'class': 'form-control'}),
            'foto_producto': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

# --- AÑADIR ESTA NUEVA CLASE ---
class InventarioForm(forms.ModelForm):
    class Meta:
        model = Inventario
        # Excluimos 'producto' porque se asignará automáticamente
        fields = ['almacen_ubicacion', 'cantidad_disponible', 'costo_unitario']
        
        widgets = {
            'almacen_ubicacion': forms.TextInput(attrs={'class': 'form-control'}),
            'cantidad_disponible': forms.NumberInput(attrs={'class': 'form-control'}),
            'costo_unitario': forms.NumberInput(attrs={'class': 'form-control'}),
        }
# --- FIN DE LO AÑADIDO ---