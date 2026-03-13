from django.contrib import admin
from .models import Producto, Variante


class VarianteInline(admin.TabularInline):
    model = Variante
    extra = 1


class ProductoAdmin(admin.ModelAdmin):
    inlines = [VarianteInline]


admin.site.register(Producto, ProductoAdmin)