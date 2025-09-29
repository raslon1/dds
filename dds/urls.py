from django.urls import path
from . import views

urlpatterns = [
    path('', views.cashflow_list, name='cashflow_list'),
    path('create/', views.cashflow_create, name='cashflow_create'),
    path('<int:pk>/update/', views.cashflow_update, name='cashflow_update'),
    path('<int:pk>/delete/', views.cashflow_delete, name='cashflow_delete'),
    path('api/subcategories/<int:category_id>/', views.get_subcategories_by_category, name='get_subcategories_by_category'),
    path('api/categories/<str:type_name>/', views.get_categories_by_type, name='get_categories_by_type'),
]