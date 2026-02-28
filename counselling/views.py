from django.shortcuts import render
from pathlib import Path
import pandas as pd
from .models import Region, City, Speciality, Counsellor, AvailabilitySlot

def home(request):
    return render(request, 'counselling/home.html')

def list_data(request):
   return render(request, 'counselling/list.html', {
    'regions':      Region.objects.all(),
    'cities':       City.objects.all(),
    'specialities': Speciality.objects.all(),
    'counsellors':  Counsellor.objects.select_related('city').prefetch_related('specialities'),
    'slots':        AvailabilitySlot.objects.select_related('counsellor'),

})
    


def counselling_map(request):
    
    csv_path = Path(__file__).resolve().parent / 'management' / 'commands' / 'swenetix_real.csv'
    df = pd.read_csv(csv_path)
    return render(request, 'counselling/map.html', {'centers': df.to_dict('records')})
