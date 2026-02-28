from django.core.management.base import BaseCommand
import pandas as pd
from pathlib import Path

class Command(BaseCommand):
    help = 'Load real Ethiopian counselling centres into the DB'
    # 6 Ethiopia Health Facility Registry – Counselling only
with open(os.path.join(CSV_DIR, 'ethiopia_counseling_facilities.csv')) as f:
    for row in csv.DictReader(f):
        CounselingFacility.objects.get_or_create(
            facility_name=row['facility_name'],
            defaults={
                'region': row['region'],
                'phone': row.get('phone', ''),
                'service_type': row.get('service_type', 'Mental Health'),
                'staff_count': int(row.get('staff_count', 0)),
                'latitude': row.get('latitude') or None,
                'longitude': row.get('longitude') or None,
                'operational': row.get('operational', 'true').lower() == 'true',
            }
        )

    def handle(self, *args, **options):
        csv_path = Path(__file__).with_name('swenetix_real.csv')  # same folder
        df = pd.read_csv(csv_path)
        …  # your existing create/update logic
        self.stdout.write(self.style.SUCCESS('Data loaded'))