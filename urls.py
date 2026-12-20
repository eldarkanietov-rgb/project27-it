from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("spots/<int:spot_id>/", views.spot_detail, name="spot_detail"),
    path("reports/", views.reports_list, name="reports_list"),
    path("gear/<slug:slug>/", views.gear_detail, name="gear_detail"),
]