from django import forms
from django.core.exceptions import ValidationError
from datetime import datetime
from .models import Category, Product, Suppliers, Order_details, Orders

# ==================== MODELFORMS ====================
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['category_name', 'description']
        widgets = {
            'category_name': forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Kategoriya nomini kiriting..."
            }),
            'description': forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Kategoriya tavsifini kiriting..."
            }),
        }
        labels = {
            'category_name': 'Kategoriya Nomi',
            'description': 'Tavsif'
        }

    def clean_category_name(self):
        category_name = self.cleaned_data['category_name']
        if not category_name[0].isupper():
            raise ValidationError("Kategoriya nomi bosh harf bilan boshlanishi kerak!")
        if any(char.isdigit() for char in category_name):
            raise ValidationError("Kategoriya nomida raqam bo'lmasligi kerak!")
        return category_name

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'unit_price', 'category', 'suppliers', 'photo']
        widgets = {
            'product_name': forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Mahsulot nomini kiriting..."
            }),
            'unit_price': forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "0.00",
                "step": "0.01"
            }),
            'category': forms.Select(attrs={"class": "form-control"}),
            'suppliers': forms.Select(attrs={"class": "form-control"}),
            'photo': forms.FileInput(attrs={"class": "form-control"}),
        }
        labels = {
            'product_name': 'Mahsulot Nomi',
            'unit_price': 'Narxi',
            'category': 'Kategoriya',
            'suppliers': 'Yetkazib Beruvchi',
            'photo': 'Mahsulot Rasmi'
        }

    def clean_product_name(self):
        product_name = self.cleaned_data['product_name']
        invalid_chars = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '_', '+', '=', '{', '}', '[', ']', '|', '\\', ':', ';', '"', "'", '<', '>', ',', '.', '?', '/']
        if any(char in product_name for char in invalid_chars):
            raise ValidationError("Mahsulot nomida maxsus belgilar bo'lmasligi kerak!")
        return product_name

    def clean_unit_price(self):
        unit_price = self.cleaned_data['unit_price']
        if unit_price <= 1:
            raise ValidationError("Narx 1$ dan baland bo'lishi kerak!")
        if unit_price > 10:
            raise ValidationError("Narx 10$ dan past bo'lishi kerak!")
        return unit_price

class SuppliersForm(forms.ModelForm):
    class Meta:
        model = Suppliers
        fields = ['company_name', 'contact_name', 'contact_title', 'address', 'city', 'region', 'country', 'phone']
        widgets = {
            'company_name': forms.TextInput(attrs={"class": "form-control"}),
            'contact_name': forms.TextInput(attrs={"class": "form-control"}),
            'contact_title': forms.TextInput(attrs={"class": "form-control"}),
            'address': forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            'city': forms.TextInput(attrs={"class": "form-control"}),
            'region': forms.TextInput(attrs={"class": "form-control"}),
            'country': forms.TextInput(attrs={"class": "form-control"}),
            'phone': forms.TextInput(attrs={"class": "form-control"}),
        }

    def clean_city(self):
        city = self.cleaned_data['city']
        if not city[0].isupper():
            raise ValidationError("Shahar nomi bosh harf bilan boshlanishi kerak!")
        return city

    def clean_region(self):
        region = self.cleaned_data['region']
        if not region[0].isupper():
            raise ValidationError("Viloyat nomi bosh harf bilan boshlanishi kerak!")
        return region

    def clean_country(self):
        country = self.cleaned_data['country']
        if not country[0].isupper():
            raise ValidationError("Mamlakat nomi bosh harf bilan boshlanishi kerak!")
        return country

class Order_detailsForm(forms.ModelForm):
    class Meta:
        model = Order_details
        fields = ['product', 'unit_price', 'quantity']
        widgets = {
            'product': forms.Select(attrs={"class": "form-control"}),
            'unit_price': forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            'quantity': forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
        }

class OrdersForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['order_date', 'required_date', 'order_dtls']
        widgets = {
            'order_date': forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            'required_date': forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            'order_dtls': forms.Select(attrs={"class": "form-control"}),
        }

    def clean_order_date(self):
        order_date = self.cleaned_data['order_date']
        min_date = datetime(2025, 1, 1)
        if order_date < min_date:
            raise ValidationError("Buyurtma sanasi 2025-01-01 dan keyin bo'lishi kerak!")
        return order_date