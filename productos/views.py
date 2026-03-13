from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Producto

def about_me(request):
    return render(request, 'about.html')

# HOME
def home(request):
    productos = Producto.objects.all()[:3]
    return render(request, 'home.html', {'productos': productos})


# LISTA DE PRODUCTOS
class ProductListView(ListView):
    model = Producto
    template_name = 'productos/productos.html'
    context_object_name = 'productos'


# DETALLE DE PRODUCTO
class ProductDetailView(DetailView):
    model = Producto
    template_name = 'productos/producto_detalle.html'


# CREAR PRODUCTO
class ProductCreateView(CreateView):
    model = Producto
    fields = ['nombre', 'descripcion', 'imagen', 'activo']
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('product_list')


# EDITAR PRODUCTO
class ProductUpdateView(UpdateView):
    model = Producto
    fields = ['nombre', 'descripcion', 'imagen', 'activo']
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('product_list')


# ELIMINAR PRODUCTO
class ProductDeleteView(DeleteView):
    model = Producto
    template_name = 'productos/producto_confirm_delete.html'
    success_url = reverse_lazy('product_list')

