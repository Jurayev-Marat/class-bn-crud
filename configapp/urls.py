# from django.urls import path
# from .views import (
#     HomeView,
#     # Category
#     CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView,
#     # Product
#     ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView, ProductDetailView,
#     # Suppliers
#     SuppliersListView, SuppliersCreateView, SuppliersUpdateView, SuppliersDeleteView,
#     # Order Details
#     OrderDetailsListView, OrderDetailsCreateView, OrderDetailsUpdateView, OrderDetailsDeleteView,
#     # Orders
#     OrdersListView, OrdersCreateView, OrdersUpdateView, OrdersDeleteView,
# )
#
# urlpatterns = [
#     # BOSH SAHIFA
#     path('', HomeView.as_view(), name='home'),
#
#     # CATEGORY URLlari
#     path('categories/', CategoryListView.as_view(), name='category_list'),
#     path('categories/add/', CategoryCreateView.as_view(), name='category_create'),
#     path('categories/<int:pk>/edit/', CategoryUpdateView.as_view(), name='category_update'),
#     path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete'),
#
#     # PRODUCT URLlari
#     path('products/', ProductListView.as_view(), name='product_list'),
#     path('products/add/', ProductCreateView.as_view(), name='product_create'),
#     path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
#     path('products/<int:pk>/edit/', ProductUpdateView.as_view(), name='product_update'),
#     path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),
#
#     # SUPPLIERS URLlari
#     path('suppliers/', SuppliersListView.as_view(), name='suppliers_list'),
#     path('suppliers/add/', SuppliersCreateView.as_view(), name='suppliers_create'),
#     path('suppliers/<int:pk>/edit/', SuppliersUpdateView.as_view(), name='suppliers_update'),
#     path('suppliers/<int:pk>/delete/', SuppliersDeleteView.as_view(), name='suppliers_delete'),
#
#     # ORDER DETAILS URLlari
#     path('order-details/', OrderDetailsListView.as_view(), name='order_details_list'),
#     path('order-details/add/', OrderDetailsCreateView.as_view(), name='order_details_create'),
#     path('order-details/<int:pk>/edit/', OrderDetailsUpdateView.as_view(), name='order_details_update'),
#     path('order-details/<int:pk>/delete/', OrderDetailsDeleteView.as_view(), name='order_details_delete'),
#
#     # ORDERS URLlari
#     path('orders/', OrdersListView.as_view(), name='orders_list'),
#     path('orders/add/', OrdersCreateView.as_view(), name='orders_create'),
#     path('orders/<int:pk>/edit/', OrdersUpdateView.as_view(), name='orders_update'),
#     path('orders/<int:pk>/delete/', OrdersDeleteView.as_view(), name='orders_delete'),
# ]
from django.urls import path
from .views import (
    # Home
    HomeView,

    # Category - CLASS BASED
    CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView,

    # Product - CLASS BASED
    ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView, ProductDetailView,

    # Suppliers - CLASS BASED
    SuppliersListView, SuppliersCreateView, SuppliersUpdateView, SuppliersDeleteView,

    # Order Details - CLASS BASED
    OrderDetailsListView, OrderDetailsCreateView, OrderDetailsUpdateView, OrderDetailsDeleteView,

    # Orders - CLASS BASED
    OrdersListView, OrdersCreateView, OrdersUpdateView, OrdersDeleteView,
)

urlpatterns = [
    # BOSH SAHIFA - CLASS BASED
    path('', HomeView.as_view(), name='home'),

    # ==================== CATEGORY URLS - CLASS BASED ====================
    path('categories/', CategoryListView.as_view(), name='category_list'),
    path('categories/add/', CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/edit/', CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete'),

    # ==================== PRODUCT URLS - CLASS BASED ====================
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/add/', ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/edit/', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),

    # ==================== SUPPLIERS URLS - CLASS BASED ====================
    path('suppliers/', SuppliersListView.as_view(), name='suppliers_list'),
    path('suppliers/add/', SuppliersCreateView.as_view(), name='suppliers_create'),
    path('suppliers/<int:pk>/edit/', SuppliersUpdateView.as_view(), name='suppliers_update'),
    path('suppliers/<int:pk>/delete/', SuppliersDeleteView.as_view(), name='suppliers_delete'),

    # ==================== ORDER DETAILS URLS - CLASS BASED ====================
    path('order-details/', OrderDetailsListView.as_view(), name='order_details_list'),
    path('order-details/add/', OrderDetailsCreateView.as_view(), name='order_details_create'),
    path('order-details/<int:pk>/edit/', OrderDetailsUpdateView.as_view(), name='order_details_update'),
    path('order-details/<int:pk>/delete/', OrderDetailsDeleteView.as_view(), name='order_details_delete'),

    # ==================== ORDERS URLS - CLASS BASED ====================
    path('orders/', OrdersListView.as_view(), name='orders_list'),
    path('orders/add/', OrdersCreateView.as_view(), name='orders_create'),
    path('orders/<int:pk>/edit/', OrdersUpdateView.as_view(), name='orders_update'),
    path('orders/<int:pk>/delete/', OrdersDeleteView.as_view(), name='orders_delete'),

    # ==================== ESKI FUNCTION-BASED URL LAR (Ixtiyoriy - o'chirish mumkin) ====================
    # Agar Class-Based ishlasa, eski URL larni o'chirishingiz mumkin
    # path('category/<int:pk>/', category, name='category'),
    # path('add_category/', add_category, name='add_category'),
    # path('add_product/', add_product, name='add_product'),
    # path('add_suppliers/', add_suppliers, name='add_suppliers'),
    # path('add_order_details/', add_order_details, name='add_order_details'),
    # path('add_orders/', add_orders, name='add_orders'),
    # path('delete_category/<int:pk>/', delete_category, name='delete_category'),
    # path('delete_product/<int:pk>/', delete_product, name='delete_product'),
    # path('delete_supplier/<int:pk>/', delete_supplier, name='delete_supplier'),
    # path('delete_order_detail/<int:pk>/', delete_order_detail, name='delete_order_detail'),
    # path('delete_order/<int:pk>/', delete_order, name='delete_order'),
    # path('update_category/<int:pk>/', update_category, name='update_category'),
    # path('update_product/<int:pk>/', update_product, name='update_product'),
    # path('update_supplier/<int:pk>/', update_supplier, name='update_supplier'),
    # path('update_order_detail/<int:pk>/', update_order_detail, name='update_order_detail'),
    # path('update_order/<int:pk>/', update_order, name='update_order'),
]