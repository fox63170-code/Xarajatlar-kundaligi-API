from datetime import date, timedelta

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Category, Expense


class ExpenseTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(nomi='Oziq-ovqat')

    def test_create_expense_ok(self):
        data = {
            'kategoriya': self.category.id,
            'summa': '50000',
            'izoh': 'non',
            'xarajat_sanasi': str(date.today()),
        }
        response = self.client.post('/api/expenses/', data, format='json')
        self.assertEqual(response.status_code, 201)

    def test_create_expense_with_new_category_id(self):
        # kategoriya 2 hali yoq, lekin xarajat yaratish ishlashi kerak
        data = {
            'kategoriya': 2,
            'summa': '10000',
            'izoh': 'test',
            'xarajat_sanasi': str(date.today()),
        }
        response = self.client.post('/api/expenses/', data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Category.objects.filter(id=2).exists())

    def test_negative_amount_error(self):
        data = {
            'kategoriya': self.category.id,
            'summa': '-100',
            'izoh': 'test',
            'xarajat_sanasi': str(date.today()),
        }
        response = self.client.post('/api/expenses/', data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_future_date_error(self):
        kelajak = date.today() + timedelta(days=5)
        data = {
            'kategoriya': self.category.id, 
            'summa': '10000',
            'izoh': 'test',
            'xarajat_sanasi': str(kelajak),
        }
        response = self.client.post('/api/expenses/', data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_summary_endpoint(self):
        Expense.objects.create(
            kategoriya=self.category,
            summa=800000,
            izoh='ovqat',
            xarajat_sanasi=date.today(),
        )
        cat2 = Category.objects.create(nomi='Transport')
        Expense.objects.create(
            kategoriya=cat2,
            summa=450000,
            izoh='taxi',
            xarajat_sanasi=date.today(),
        )

        response = self.client.get('/api/summary/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['total'], 1250000)
