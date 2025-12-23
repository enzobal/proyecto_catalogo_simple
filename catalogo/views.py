from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django import forms
from django.shortcuts import render, redirect, get_object_or_404

from .models import Producto, ProductoImagen
from .forms import ProductoForm, ProductoImagenForm

from django.contrib.auth.decorators import user_passes_test

def es_superusuario(user):
    return user.is_superuser






@user_passes_test(es_superusuario)
def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')






#  ////////////////   REFERIDO  PRODUCTO EDITAR, ELIMINAR, LISTA, CREAR////////////

from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm

@user_passes_test(es_superusuario)
def admin_lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'admin/productos/lista.html', {'productos': productos})

@user_passes_test(es_superusuario)
def admin_crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'admin/productos/crear.html', {'form': form})

@user_passes_test(es_superusuario)
def admin_editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('admin_lista_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'admin/productos/editar.html', {'form': form, 'producto': producto})

@user_passes_test(es_superusuario)
def admin_eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('admin_lista_productos')


# /// VISTA PUBLICA========//////////////////////////

def catalogo_publico(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()

    categoria_id = request.GET.get("categoria")
    query = request.GET.get("q")

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    if query:
        productos = productos.filter(nombre__icontains=query)

    return render(request, 'public/catalogo.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria_actual': int(categoria_id) if categoria_id else None
    })



def detalle_producto(request, slug):
    producto = get_object_or_404(Producto, slug=slug)
    return render(request, 'public/detalle_producto.html', {
        'producto': producto
    })


#  CRUD DE IMAGENES MULTIPLES////////////////////
@user_passes_test(es_superusuario)
def admin_galeria_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    imagenes = producto.imagenes.all()

    if request.method == 'POST':
        form = ProductoImagenForm(request.POST, request.FILES)
        if form.is_valid():
            nueva_img = form.save(commit=False)
            nueva_img.producto = producto
            nueva_img.save()
            return redirect('admin_galeria_producto', id=id)
    else:
        form = ProductoImagenForm()

    return render(request, 'admin/productos/galeria.html', {
        'producto': producto,
        'imagenes': imagenes,
        'form': form
    })

@user_passes_test(es_superusuario)
def admin_eliminar_imagen(request, id, img_id):
    imagen = get_object_or_404(ProductoImagen, id=img_id)
    imagen.delete()
    return redirect('admin_galeria_producto', id=id)


# ///// subcategoria y busqueda


from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria
from .forms import CategoriaForm
@user_passes_test(es_superusuario)
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, "admin/categorias/lista.html", {'categorias': categorias})



@user_passes_test(es_superusuario)
def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()

    return render(request, 'admin/categorias/crear.html', {
        'form': form
    })


@user_passes_test(es_superusuario)
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)

    if request.method == 'POST':
        form = CategoriaForm(request.POST, request.FILES, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'admin/categorias/editar.html', {
        'form': form
    })


@user_passes_test(es_superusuario)
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == "POST":
        categoria.delete()
        return redirect("lista_categorias")

    return render(request, "admin/categorias/eliminar.html", {'categoria': categoria})



def catalogo(request):
    categoria_id = request.GET.get("categoria")
    categorias = Categoria.objects.all()

    if categoria_id:
        productos = Producto.objects.filter(categoria_id=categoria_id)
    else:
        productos = Producto.objects.all()

    return render(request, "catalogo/catalogo.html", {
        "productos": productos,
        "categorias": categorias,
        "categoria_actual": int(categoria_id) if categoria_id else None
    })



# /////////////////////// VISTA PARA LAS CATEGORIAS ///////////////

def catalogo_categorias(request):
    categorias = Categoria.objects.filter(padre__isnull=True)
    return render(request, 'public/catalogo_categorias.html', {
        'categorias': categorias
    })

# //////////////// PRODUCTOS DE CADA  CATEGORIA //////////////

def productos_por_categoria(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug)
    productos = Producto.objects.filter(categoria=categoria)

    return render(request, 'public/producto_categorias.html', {
        'categoria': categoria,
        'productos': productos
    })
