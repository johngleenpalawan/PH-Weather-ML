CITIES={'Cabadbaran':(9.1236,125.5344),'Butuan':(8.9475,125.5406),'Manila':(14.5995,120.9842),'Quezon City':(14.6760,121.0437),'Cebu':(10.3157,123.8854),'Davao':(7.1907,125.4553),'Baguio':(16.4023,120.5960),'Iloilo':(10.7202,122.5621),'Cagayan de Oro':(8.4542,124.6319),'Legazpi':(13.1391,123.7438)}
FEATURES=['temperature_2m','relative_humidity_2m','pressure_msl','wind_speed_10m','wind_direction_10m','cloud_cover']
HOURLY=FEATURES+['weather_code']
def weather_class(code):
    if code==0:return 'Clear'
    if code in (1,2):return 'Partly Cloudy'
    if code==3:return 'Cloudy'
    if code in (45,48):return 'Foggy'
    if code in (95,96,99):return 'Stormy'
    return 'Rainy' if code in (51,53,55,56,57,61,63,65,66,67,71,73,75,77,80,81,82,85,86) else None
