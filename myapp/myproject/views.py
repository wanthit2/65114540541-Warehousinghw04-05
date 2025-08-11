from django.shortcuts import render
from clickhouse_driver import Client
from myproject.models import Ontime

def ontime_list(request):

    records = Ontime.objects.using('clickhouse').all()[:100]
    context = {'records': records}
    return render(request, 'flight.html', context)
