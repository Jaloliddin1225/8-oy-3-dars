from django.urls import path
from .views import CompanyApiView, BuildingApiView

urlpatterns = [
    path('companies', CompanyApiView.as_view()),
    path('companies/<int:pk>/', CompanyApiView.as_view()),
    path('buildings/<int:pk>/', BuildingApiView.as_view()),
    path('buildings/', BuildingApiView.as_view()),

]
