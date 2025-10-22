from django.db import models

# Modelo de la tabla PRODUCTOS_GLOBAL
class ProductoGlobal(models.Model):
    isbn = models.CharField(max_length=20, blank=True, null=True, verbose_name="ISBN")
    nombre = models.CharField(max_length=255)
    idioma = models.CharField(max_length=50)
    precio_base_usd = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio Base (USD)")
    tipo_producto = models.CharField(max_length=100, verbose_name="Tipo de Producto")
    editorial_id = models.IntegerField(help_text="ID de la editorial", verbose_name="ID Editorial")
    
    # --- ACTUALIZACIÓN: AÑADIR CAMPO DE FOTO ---
    # (Igual que 'foto_artista' en el ejemplo)
    foto_producto = models.ImageField(upload_to='img_productos/', blank=True, null=True, verbose_name="Foto del Producto")
    # --- FIN DE LA ACTUALIZACIÓN ---

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Producto Global"
        verbose_name_plural = "Productos Globales"
        ordering = ['nombre']

# Modelo de la tabla INVENTARIO
class Inventario(models.Model):
    producto = models.ForeignKey(ProductoGlobal, on_delete=models.CASCADE, related_name='inventario')
    almacen_ubicacion = models.CharField(max_length=100, verbose_name="Ubicación en Almacén")
    cantidad_disponible = models.IntegerField(verbose_name="Cantidad Disponible")
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Costo Unitario")
    ultima_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")

    def __str__(self):
        return f"{self.producto.nombre} - {self.almacen_ubicacion}"

    class Meta:
        verbose_name = "Inventario"
        verbose_name_plural = "Inventarios"
        ordering = ['-ultima_actualizacion']