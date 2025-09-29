from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import CashFlow, Status, Type, Category, SubCategory


def cashflow_list(request):
    cashflows = CashFlow.objects.all().order_by('-date')

    # Filter by parameters if provided
    status_id = request.GET.get('status')
    type_name = request.GET.get('type')
    category_id = request.GET.get('category')
    subcategory_id = request.GET.get('subcategory')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')

    if status_id:
        cashflows = cashflows.filter(status_id=status_id)
    if type_name:
        cashflows = cashflows.filter(transaction_type=type_name)
    if category_id:
        cashflows = cashflows.filter(category_id=category_id)
    if subcategory_id:
        cashflows = cashflows.filter(subcategory_id=subcategory_id)
    if date_from:
        cashflows = cashflows.filter(date__gte=date_from)
    if date_to:
        cashflows = cashflows.filter(date__lte=date_to)

    context = {
        'cashflows': cashflows,
        'statuses': Status.objects.all(),
        'types': Type.objects.all(),
        'categories': Category.objects.all(),
        'subcategories': SubCategory.objects.all(),
    }
    return render(request, 'dds/cashflow_list.html', context)


def cashflow_create(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        status_id = request.POST.get('status')
        transaction_type = request.POST.get('transaction_type')
        category_id = request.POST.get('category')
        subcategory_id = request.POST.get('subcategory')
        amount = request.POST.get('amount')
        comment = request.POST.get('comment')

        # Create new cash flow
        cashflow = CashFlow()
        cashflow.date = date
        cashflow.status_id = status_id
        cashflow.transaction_type = transaction_type
        cashflow.category_id = category_id
        cashflow.subcategory_id = subcategory_id
        cashflow.amount = amount
        cashflow.comment = comment
        cashflow.save()

        messages.success(request, 'Запись успешно создана!')
        return redirect('cashflow_list')
    else:
        context = {
            'statuses': Status.objects.all(),
            'types': Type.objects.all(),
            'categories': Category.objects.all(),
            'subcategories': SubCategory.objects.all(),
        }
        return render(request, 'dds/cashflow_form.html', context)


def cashflow_update(request, pk):
    cashflow = get_object_or_404(CashFlow, pk=pk)
    if request.method == 'POST':
        date = request.POST.get('date')
        status_id = request.POST.get('status')
        transaction_type = request.POST.get('transaction_type')
        category_id = request.POST.get('category')
        subcategory_id = request.POST.get('subcategory')
        amount = request.POST.get('amount')
        comment = request.POST.get('comment')

        cashflow.date = date
        cashflow.status_id = status_id
        cashflow.transaction_type = transaction_type
        cashflow.category_id = category_id
        cashflow.subcategory_id = subcategory_id
        cashflow.amount = amount
        cashflow.comment = comment
        cashflow.save()

        messages.success(request, 'Запись успешно обновлена!')
        return redirect('cashflow_list')
    else:
        context = {
            'cashflow': cashflow,
            'statuses': Status.objects.all(),
            'types': Type.objects.all(),
            'categories': Category.objects.all(),
            'subcategories': SubCategory.objects.all(),
        }
        return render(request, 'dds/cashflow_form.html', context)


def cashflow_delete(request, pk):
    cashflow = get_object_or_404(CashFlow, pk=pk)
    if request.method == 'POST':
        cashflow.delete()
        messages.success(request, 'Запись успешно удалена!')
        return redirect('cashflow_list')
    else:
        context = {'cashflow': cashflow}
        return render(request, 'dds/cashflow_confirm_delete.html', context)


def get_subcategories_by_category(request, category_id):
    subcategories = SubCategory.objects.filter(category_id=category_id).values('id', 'name')
    return JsonResponse(list(subcategories), safe=False)


def get_categories_by_type(request, type_name):
    try:
        type_obj = Type.objects.get(name=type_name)
        categories = Category.objects.filter(types=type_obj).values('id', 'name')
        return JsonResponse(list(categories), safe=False)
    except Type.DoesNotExist:
        return JsonResponse([], safe=False)
