from django.urls import path

from precos.views import PriceListView


urlpatterns = [
    path("precos/", PriceListView.as_view(), name="precos"),
]
