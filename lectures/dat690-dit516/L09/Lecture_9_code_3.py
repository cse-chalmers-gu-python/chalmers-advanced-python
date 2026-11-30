import requests

# WE want to read weather data for Gothenburg, on date 2026-11-15
# We want to know hourly temperature and we want to know the level of rain 


# We need to read API of open-meteo.com, 
# Current web address in browser looks like https://open-meteo.com/?latitude=57.7089&longitude=11.9746&timezone=Europe%2FBerlin&hourly=temperature_2m,rain,snowfall


# but the API (as we read their API webpage is as following)
# https://api.open-meteo.com/v1/forecast?latitude=57.7089&longitude=11.9746&hourly=temperature_2m,rain,snowfall&timezone=Europe%2FBerlin

url = 'https://open-meteo.com/'
url = "https://api.open-meteo.com/v1/forecast"

query_params = {
    'latitude': 57.789,
    'longitude': 11.9746,
    'timezone': 'Europe/Berlin',
    'hourly': ['temperature_2m','rain','snowfall']
}


try: 
    response = requests.get(url, params=query_params)
    response.raise_for_status()
    data = response.json() # what ever you want to do with your data, i simply copied it 

except requests.HTTPError as error:
    print('HTTP Error', error)

except requests.RequestException as error:
    print('Request failed with error', error)

except requests.JSONDecodeError as error:
    print("No valid json received", error)

# print(data)
# data['hourly']['time']
# data['hourly']['temperature_2m']
# data['hourly']['rain']
# data['hourly']['snowfall']

for time, temp, rain, snow in zip( data['hourly']['time'],
                                  data['hourly']['temperature_2m'],
                                  data['hourly']['rain'],
                                  data['hourly']['snowfall'] ) :
    
    print(f'{time}: {temp} and {rain} and {snow}')