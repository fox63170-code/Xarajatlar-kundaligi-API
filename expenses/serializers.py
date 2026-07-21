from datetime import date

from rest_framework import serializers

from .models import Category, Expense


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'nomi']


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['id', 'kategoriya', 'summa', 'izoh', 'xarajat_sanasi']

    def validate_summa(self, value):
        # summa 0 yoki manfiy bolmasligi kerak
        if value <= 0:
            raise serializers.ValidationError("Summa musbat bolishi kerak (0 dan katta)")
        return value

    def validate_xarajat_sanasi(self, value):
        # kelajakdagi sana bolmasligi kerak
        bugun = date.today()
        if value > bugun:
            raise serializers.ValidationError("Xarajat sanasi kelajakda bolishi mumkin emas")
        return value
