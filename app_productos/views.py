from django.shortcuts import render, get_object_or_404, redirect
from .models import ProductoGlobal, Inventario
from .forms import ProductoForm, InventarioForm

# --- VISTAS DE PRODUCTO ---

def listar_productos(request):
    productos = ProductoGlobal.objects.all()
    return render(request, 'listar_productos.html', {'productos': productos})

def detalle_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_productos:listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Crear Producto'})

def editar_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app_productos:detalle_producto', producto_id=producto.id)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Editar Producto'})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app_productos:listar_productos')
    return render(request, 'confirmar_borrar.html', {'producto': producto})

# --- VISTAS DE INVENTARIO ---

def crear_inventario(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    
    if request.method == 'POST':
        form = InventarioForm(request.POST)
        if form.is_valid():
            inventario = form.save(commit=False)
            inventario.producto = producto
            inventario.save()
            return redirect('app_productos:detalle_producto', producto_id=producto.id)
    else:
        form = InventarioForm()
        
    return render(request, 'formulario_inventario.html', {
        'form': form, 
        'producto': producto,
        'titulo': 'Añadir Inventario'
    })

def editar_inventario(request, producto_id, inventario_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    inventario = get_object_or_404(Inventario, pk=inventario_id)
    
    if request.method == 'POST':
        form = InventarioForm(request.POST, instance=inventario)
        if form.is_valid():
            form.save()
            return redirect('app_productos:detalle_producto', producto_id=producto.id)
    else:
        form = InventarioForm(instance=inventario)
        
    return render(request, 'formulario_inventario.html', {
        'form': form, 
        'producto': producto,
        'titulo': 'Editar Inventario'
    })

def borrar_inventario(request, producto_id, inventario_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    inventario = get_object_or_404(Inventario, pk=inventario_id)
    
    if request.method == 'POST':
        inventario.delete()
        return redirect('app_productos:detalle_producto', producto_id=producto.id)
        
    return render(request, 'confirmar_borrar_inventario.html', {
        'inventario': inventario,
        'producto': producto
    })