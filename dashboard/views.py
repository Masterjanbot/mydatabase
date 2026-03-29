from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import DailySalesReport, SystemMetrics, Notification


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/dashboard_fixed.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add dashboard context here
        return context


class AnalyticsView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/analytics_responsive.html'


class ReportsView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/reports.html'


class NotificationView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/notifications.html'
