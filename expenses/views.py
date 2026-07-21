from django.db.models import Sum
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from .models import Category, Expense
from .serializers import CategorySerializer, ExpenseSerializer


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ExpenseViewSet(ModelViewSet):
    queryset = Expense.objects.all().order_by('-xarajat_sanasi')
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        # filtrlash uchun
        qs = Expense.objects.all().order_by('-xarajat_sanasi')

        category_id = self.request.query_params.get('category')
        if category_id:
            qs = qs.filter(kategoriya_id=category_id)

        from_date = self.request.query_params.get('from_date')
        to_date = self.request.query_params.get('to_date')

        if from_date:
            qs = qs.filter(xarajat_sanasi__gte=from_date)
        if to_date:
            qs = qs.filter(xarajat_sanasi__lte=to_date)

        return qs


class SummaryView(APIView):
    def get(self, request):
        # umumiy summa
        total_result = Expense.objects.aggregate(total=Sum('summa'))
        total = total_result['total']
        if total is None:
            total = 0

        # kategoriya boyicha - ORM ishlatamiz, loop yoq
        by_category_qs = (
            Expense.objects
            .values('kategoriya__nomi')
            .annotate(total=Sum('summa'))
            .order_by('kategoriya__nomi')
        )

        by_category = []
        for item in by_category_qs:
            by_category.append({
                'category': item['kategoriya__nomi'],
                'total': item['total'],
            })

        data = {
            'total': total,
            'by_category': by_category,
        }
        return Response(data, status=status.HTTP_200_OK)
