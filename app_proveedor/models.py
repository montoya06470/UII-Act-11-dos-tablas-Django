from django.db import models

class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, help_text="Nombre del proveedor")
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion = models.TextField()
    imagen = models.ImageField(upload_to='img_proveedores/', blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"


class Producto(models.Model):
    id_producto = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    id_categoria = models.CharField(max_length=50)
    precio_u = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField()
    descripcion = models.TextField()
    id_proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, related_name='productos')

    def __str__(self):
        return f"{self.nombre} - {self.id_proveedor.nombre}"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
