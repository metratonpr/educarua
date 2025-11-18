from django.shortcuts import render
from django.views.generic import TemplateView


class HomeView(TemplateView):
    """View para servir o index.html do frontend"""
    template_name = 'index.html'
