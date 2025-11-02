from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.db.models import Q
from decimal import Decimal
from .models import Category, Product, Suppliers, Order_details, Orders
from .forms import CategoryForm, ProductForm, SuppliersForm, Order_detailsForm, OrdersForm


# ==================== CATEGORY CBV ====================
class CategoryListView(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'
    paginate_by = 10


class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Kategoriya muvaffaqiyatli qoʻshildi!')
        return super().form_valid(form)


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        messages.success(self.request, '✏️ Kategoriya muvaffaqiyatli yangilandi!')
        return super().form_valid(form)


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'delete_confirm.html'
    success_url = reverse_lazy('category_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '🗑️ Kategoriya muvaffaqiyatli oʻchirildi!')
        return super().delete(request, *args, **kwargs)


# ==================== PRODUCT CBV ====================
class ProductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'
    paginate_by = 12
    ordering = ['-created_at']


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Mahsulot muvaffaqiyatli qoʻshildi!')
        return super().form_valid(form)


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, '✏️ Mahsulot muvaffaqiyatli yangilandi!')
        return super().form_valid(form)


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'delete_confirm.html'
    success_url = reverse_lazy('product_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '🗑️ Mahsulot muvaffaqiyatli oʻchirildi!')
        return super().delete(request, *args, **kwargs)


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'


# ==================== SUPPLIERS CBV ====================
class SuppliersListView(ListView):
    model = Suppliers
    template_name = 'suppliers_list.html'
    context_object_name = 'suppliers'
    paginate_by = 10


class SuppliersCreateView(CreateView):
    model = Suppliers
    form_class = SuppliersForm
    template_name = 'suppliers_form.html'
    success_url = reverse_lazy('suppliers_list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Yetkazib beruvchi muvaffaqiyatli qoʻshildi!')
        return super().form_valid(form)


class SuppliersUpdateView(UpdateView):
    model = Suppliers
    form_class = SuppliersForm
    template_name = 'suppliers_form.html'
    success_url = reverse_lazy('suppliers_list')

    def form_valid(self, form):
        messages.success(self.request, '✏️ Yetkazib beruvchi muvaffaqiyatli yangilandi!')
        return super().form_valid(form)


class SuppliersDeleteView(DeleteView):
    model = Suppliers
    template_name = 'delete_confirm.html'
    success_url = reverse_lazy('suppliers_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '🗑️ Yetkazib beruvchi muvaffaqiyatli oʻchirildi!')
        return super().delete(request, *args, **kwargs)


# ==================== ORDER DETAILS CBV ====================
class OrderDetailsListView(ListView):
    model = Order_details
    template_name = 'order_details_list.html'
    context_object_name = 'order_details'
    paginate_by = 10


class OrderDetailsCreateView(CreateView):
    model = Order_details
    form_class = Order_detailsForm
    template_name = 'order_details_form.html'
    success_url = reverse_lazy('order_details_list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Buyurtma tafsiloti muvaffaqiyatli qoʻshildi!')
        return super().form_valid(form)


class OrderDetailsUpdateView(UpdateView):
    model = Order_details
    form_class = Order_detailsForm
    template_name = 'order_details_form.html'
    success_url = reverse_lazy('order_details_list')

    def form_valid(self, form):
        messages.success(self.request, '✏️ Buyurtma tafsiloti muvaffaqiyatli yangilandi!')
        return super().form_valid(form)


class OrderDetailsDeleteView(DeleteView):
    model = Order_details
    template_name = 'delete_confirm.html'
    success_url = reverse_lazy('order_details_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '🗑️ Buyurtma tafsiloti muvaffaqiyatli oʻchirildi!')
        return super().delete(request, *args, **kwargs)


# ==================== ORDERS CBV ====================
class OrdersListView(ListView):
    model = Orders
    template_name = 'orders_list.html'
    context_object_name = 'orders'
    paginate_by = 10
    ordering = ['-order_date']


class OrdersCreateView(CreateView):
    model = Orders
    form_class = OrdersForm
    template_name = 'orders_form.html'
    success_url = reverse_lazy('orders_list')

    def form_valid(self, form):
        messages.success(self.request, '✅ Buyurtma muvaffaqiyatli qoʻshildi!')
        return super().form_valid(form)


class OrdersUpdateView(UpdateView):
    model = Orders
    form_class = OrdersForm
    template_name = 'orders_form.html'
    success_url = reverse_lazy('orders_list')

    def form_valid(self, form):
        messages.success(self.request, '✏️ Buyurtma muvaffaqiyatli yangilandi!')
        return super().form_valid(form)


class OrdersDeleteView(DeleteView):
    model = Orders
    template_name = 'delete_confirm.html'
    success_url = reverse_lazy('orders_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '🗑️ Buyurtma muvaffaqiyatli oʻchirildi!')
        return super().delete(request, *args, **kwargs)


# ==================== HOME/DASHBOARD ====================
class HomeView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.all().order_by('-created_at')[:8]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()[:5]
        context['categories_count'] = Category.objects.count()
        context['products_count'] = Product.objects.count()
        context['suppliers_count'] = Suppliers.objects.count()
        context['orders_count'] = Orders.objects.count()
        return context


# HomeView ni yangilang
class HomeView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.all().order_by('-created_at')[:8]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()[:6]
        context['suppliers'] = Suppliers.objects.all()[:6]
        context['orders'] = Orders.objects.all().order_by('-order_date')[:6]
        context['categories_count'] = Category.objects.count()
        context['products_count'] = Product.objects.count()
        context['suppliers_count'] = Suppliers.objects.count()
        context['orders_count'] = Orders.objects.count()
        return context