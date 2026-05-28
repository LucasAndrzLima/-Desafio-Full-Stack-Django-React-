from drf_spectacular.utils import (
    OpenApiExample,
    OpenApiParameter,
    OpenApiResponse,
    extend_schema,
    inline_serializer,
)
from rest_framework import serializers
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from precos.serializers import ExternalPriceResponseSerializer, PriceQuerySerializer
from precos.services import ExternalPriceServiceError, fetch_external_prices


class PriceListView(APIView):
    @extend_schema(
        summary="Consulta os precos de tapetes",
        description=(
            "Recebe uma data por query string, consulta a API externa da loja "
            "e retorna os precos obtidos junto com a data informada."
        ),
        parameters=[
            OpenApiParameter(
                name="data",
                description="Data atual no formato AAAA-MM-DD.",
                required=True,
                type=str,
                location=OpenApiParameter.QUERY,
                examples=[
                    OpenApiExample("Exemplo", value="2026-05-27"),
                ],
            )
        ],
        responses={
            200: ExternalPriceResponseSerializer,
            400: OpenApiResponse(
                response=inline_serializer(
                    name="ValidationErrorResponse",
                    fields={
                        "data": serializers.ListField(
                            child=serializers.CharField(),
                        )
                    },
                ),
                examples=[
                    OpenApiExample(
                        "Data invalida",
                        value={
                            "data": [
                                (
                                    "Date has wrong format. Use one of these "
                                    "formats instead: YYYY-MM-DD."
                                )
                            ]
                        },
                    )
                ],
            ),
            503: OpenApiResponse(
                response=inline_serializer(
                    name="ExternalApiErrorResponse",
                    fields={"erro": serializers.CharField()},
                ),
                examples=[
                    OpenApiExample(
                        "API externa indisponivel",
                        value={
                            "erro": (
                                "Nao foi possivel consultar os precos no momento. "
                                "Tente novamente mais tarde."
                            )
                        },
                    )
                ],
            ),
        },
    )
    def get(self, request):
        query_serializer = PriceQuerySerializer(data=request.query_params)
        query_serializer.is_valid(raise_exception=True)

        try:
            prices = fetch_external_prices()
        except ExternalPriceServiceError:
            return Response(
                {
                    "erro": (
                        "Nao foi possivel consultar os precos no momento. "
                        "Tente novamente mais tarde."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        return Response(
            {
                "data": query_serializer.validated_data["data"],
                "precos": prices,
            }
        )
