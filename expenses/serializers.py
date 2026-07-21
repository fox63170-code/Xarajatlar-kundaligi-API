from datetime import date

from rest_framework import serializers

from .models import Category, Expense


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'nomi']


class ExpenseSerializer(serializers.ModelSerializer):
    # id yuboriladi, agar bunday kategoriya bolmasa avtomatik yaratiladi
    kategoriya = serializers.IntegerField(write_only=True)

    class Meta:
        model = Expense
        fields = ['id', 'kategoriya', 'summa', 'izoh', 'xarajat_sanasi']

    def _get_or_create_category(self, kat_id):
        cat, created = Category.objects.get_or_create(
            id=kat_id,
            defaults={'nomi': f'Kategoriya {kat_id}'},
        )
        return cat

    def create(self, validated_data):
        kat_id = validated_data.pop('kategoriya')
        validated_data['kategoriya'] = self._get_or_create_category(kat_id)
        return Expense.objects.create(**validated_data)

    def update(self, instance, validated_data):
        if 'kategoriya' in validated_data:
            kat_id = validated_data.pop('kategoriya')
            validated_data['kategoriya'] = self._get_or_create_category(kat_id)
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        return {
            'id': instance.id,
            'kategoriya': instance.kategoriya_id,
            'summa': instance.summa,
            'izoh': instance.izoh,
            'xarajat_sanasi': instance.xarajat_sanasi,
        }

    def validate_summa(self, value):
    
        if value <= 0:
            raise serializers.ValidationError("Summani hech bolmaganda 0 dan kottoro qil mazgi")
        return value

    def validate_xarajat_sanasi(self, value):
     
        bugun = date.today()
        if value > bugun:
            raise serializers.ValidationError("Daun misan? datani kelajkda qilma!")
        return value
