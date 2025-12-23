from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # PARA VER CATEGORIA Y LOS PRODUCTOS DE CADA CATEGORIAS
    path('catalogo_categoria', views.catalogo_categorias, name='catalogo_categorias'),
    
    path('categoria/<slug:slug>/', views.productos_por_categoria, name='productos_por_categoria'),

    # ///////////////////////

    path('panel/', views.admin_dashboard, name='admin_dashboard'),
#  PRODUCTO, CRAER, EDITAR, ELIMINAR, LISTA
    path('panel/productos/', views.admin_lista_productos, name='admin_lista_productos'),
    path('panel/productos/crear/', views.admin_crear_producto, name='admin_crear_producto'),
    path('panel/productos/editar/<int:id>/', views.admin_editar_producto, name='admin_editar_producto'),
    path('panel/productos/eliminar/<int:id>/', views.admin_eliminar_producto, name='admin_eliminar_producto'),
        # CATALOGO PÚBLICO
    path('', views.catalogo_publico, name='catalogo_publico'),
    path('producto/<slug:slug>/', views.detalle_producto, name='detalle_producto'),

    # Galería de imágenes
    path('panel/productos/<int:id>/galeria/', views.admin_galeria_producto, name='admin_galeria_producto'),
    path('panel/productos/<int:id>/galeria/eliminar/<int:img_id>/', views.admin_eliminar_imagen, name='admin_eliminar_imagen'),
    # subcategoria y budqueda
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/crear/', views.crear_categoria, name='crear_categoria'),
    path('categorias/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/eliminar/<int:id>/', views.eliminar_categoria, name='eliminar_categoria'),

]
