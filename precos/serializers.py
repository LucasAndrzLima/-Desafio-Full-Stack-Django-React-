from rest_framework import serializers


class PriceQuerySerializer(serializers.Serializer):
    data = serializers.DateField(
        required=True,
        input_formats=["%Y-%m-%d"],
        help_text="Data da consulta no formato AAAA-MM-DD. Exemplo: 2026-05-27.",
    )


class ExternalPriceSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    nome = serializers.CharField()
    tipo = serializers.IntegerField()
    valor_m2 = serializers.FloatField()


class ExternalPriceResponseSerializer(serializers.Serializer):
    data = serializers.DateField()
    precos = ExternalPriceSerializer(many=True)
