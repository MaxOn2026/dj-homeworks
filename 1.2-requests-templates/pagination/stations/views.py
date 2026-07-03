from csv import DictReader

from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse

from pagination.settings import BUS_STATION_CSV


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    with open(BUS_STATION_CSV, 'r', encoding='utf-8') as f:
        bus_stations_list = list(DictReader(f))

        paginator = Paginator(bus_stations_list, 25)
        page_number = request.GET.get('page', 1)
        page = paginator.get_page(page_number)
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице


    context = {
        'bus_stations': page,
        'page': page,
    }
    return render(request, 'stations/index.html', context)
