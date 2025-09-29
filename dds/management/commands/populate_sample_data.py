from django.core.management.base import BaseCommand
from django.utils import timezone
from dds.models import Status, Type, Category, SubCategory, CashFlow
import random
from decimal import Decimal


class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        # Create statuses if they don't exist
        statuses = ['Бизнес', 'Личное', 'Налог']
        for status_name in statuses:
            status, created = Status.objects.get_or_create(name=status_name)
            if created:
                self.stdout.write(f'Created status: {status_name}')

        # Create types if they don't exist
        types = ['Пополнение', 'Списание']
        for type_name in types:
            type_obj, created = Type.objects.get_or_create(name=type_name)
            if created:
                self.stdout.write(f'Created type: {type_name}')

        # Create categories if they don't exist
        categories_data = {
            'Инфраструктура': ['VPS', 'Proxy'],
            'Маркетинг': ['Farpost', 'Avito']
        }

        expense_type = Type.objects.get(name='Списание')

        for category_name, subcategories in categories_data.items():
            category, created = Category.objects.get_or_create(name=category_name)
            if created:
                # Link category to expense type
                category.types.add(expense_type)
                self.stdout.write(f'Created category: {category_name}')

            # Create subcategories
            for subcategory_name in subcategories:
                subcategory, created = SubCategory.objects.get_or_create(
                    name=subcategory_name,
                    category=category
                )
                if created:
                    self.stdout.write(f'  Created subcategory: {subcategory_name}')

        # Create sample cash flow entries
        statuses = Status.objects.all()
        categories = Category.objects.all()

        sample_comments = [
            'Оплата за сервер',
            'Рекламные расходы',
            'Покупка оборудования',
            'Оплата услуг',
            'Зарплата сотруднику',
            'Налоговый платеж'
        ]

        for i in range(20):
            # Randomly select related objects
            status = random.choice(statuses)
            category = random.choice(categories)
            subcategory = random.choice(list(category.subcategories.all()) or [None])

            if not subcategory:
                continue

            # Determine transaction type based on category
            transaction_type = 'Списание' if expense_type in category.types.all() else 'Пополнение'

            # Create cash flow entry
            CashFlow.objects.create(
                status=status,
                transaction_type=transaction_type,
                category=category,
                subcategory=subcategory,
                amount=Decimal(random.randint(100, 10000)),
                comment=random.choice(sample_comments)
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample data')
        )
