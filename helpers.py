import random
from datetime import datetime, timedelta
from data import rent_days, scooter_colour


info_client = {
    'name': random.choice(['Борис', 'Томми', 'Джейсон']),
    'last_name': random.choice(['Бритва', 'Цыган', 'Турецкий']),
    'address': random.choice(['ул. Молодёжная', 'Северный проспект']) +' '+ str(random.randint(1,99)),
    'metro': random.choice(['Сокольники', 'Павелецкая' ,'Аэропорт']),
    'phone': f'+7{random.randint(100000000, 999999999)}'
}

about_scooter_rent = {
    'rent_day': random.choice(rent_days),
    'colour': random.choice(scooter_colour)
}

def generate_date_rent():
    current_date = datetime.now()
    next_date = current_date + timedelta(days=1)
    return next_date.strftime("%d.%m.%Y")