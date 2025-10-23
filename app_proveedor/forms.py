from django import forms
from .models import Proveedor, Producto

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = [
            'nombre',
            'contacto',
            'telefono',
            'correo',
            'direccion',
            'imagen'
        ]

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = [
            'nombre',
            'id_categoria',
            'precio_u',
            'stock',
            'descripcion',
            'id_proveedor'
        ]
