from datetime import date
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from precos.services import ExternalPriceServiceError


class PriceListViewTests(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.url = reverse("precos")

    @patch("precos.views.fetch_external_prices")
    def test_returns_external_prices_with_requested_date(self, mocked_fetch):
        mocked_fetch.return_value = [
            {"id": 1, "nome": "Retangulo", "tipo": 4, "valor_m2": 2.46}
        ]

        response = self.client.get(self.url, {"data": "2026-05-27"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.json(),
            {
                "data": "2026-05-27",
                "precos": [
                    {"id": 1, "nome": "Retangulo", "tipo": 4, "valor_m2": 2.46}
                ],
            },
        )
        mocked_fetch.assert_called_once_with()

    def test_requires_valid_date(self):
        response = self.client.get(self.url, {"data": "27-05-2026"})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("data", response.json())

    @patch("precos.views.fetch_external_prices")
    def test_returns_friendly_error_when_external_api_fails(self, mocked_fetch):
        mocked_fetch.side_effect = ExternalPriceServiceError()

        response = self.client.get(self.url, {"data": date.today().isoformat()})

        self.assertEqual(response.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertEqual(
            response.json(),
            {
                "erro": (
                    "Nao foi possivel consultar os precos no momento. "
                    "Tente novamente mais tarde."
                )
            },
        )
