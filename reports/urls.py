from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_issue, name='report_issue'),
    path('home/', views.home, name='home'),
    path('success/<int:issue_id>/', views.report_success, name='report_success'),
]