# Data sources, provenance, and reuse



This note records what can be verified from the project’s uploaded source CSV and the public source documentation. It does not substitute for the API plan or licence terms that applied to the person who collected the data. Update the **Collection details to confirm** section from the original acquisition records before treating the provenance record as complete.



## Dataset inspected



The supplied file `openweather_weather_airpollution_top3cities_per_country.csv` contains **128,323 rows and 88 columns**. The time fields span 24 April 2026 through 29 November 2026. It contains pollutant and AQI fields, including `aqi`, `pm2_5`, `pm10`, `co`, `no`, `no2`, `o3`, `so2`, and `nh3`; weather fields, including temperature, humidity, pressure, wind, cloud, rain, and snow measures; and location/time fields.



In the file, `source_weather` and `source_air` are labelled `OpenWeather`. `source_city_selection` is labelled `GeoNames cities15000 + countryInfo`. These labels establish the declared providers and selection basis, but do not identify the exact API endpoints, account/subscription plan, request parameters, or specific GeoNames download snapshot used.



There are 209 distinct country codes. The file has 599 distinct `city_name` strings but 597 distinct `geonameid` values. For reproducible reporting, use GeoNames ID as the city key and report **597 distinct GeoNames city IDs**; explain that the 599 figure counts distinct name strings, not unique IDs. The supplied CSV has no exact duplicate rows. No row has a duplicate `geonameid` + `collection_time_utc` pair among non-missing collection timestamps. There are 583 missing `collection_time_utc` values; `air_datetime_utc` and `weather_datetime_utc` are populated for all rows in this file.



## Source documentation and attribution



### OpenWeather



The dataset labels its weather and air-quality measurements as OpenWeather data. The applicable product documentation includes the [Weather API overview](https://openweathermap.org/api) and the [Air Pollution API documentation](https://openweathermap.org/api/air-pollution). The Air Pollution API documentation describes AQI and pollutant components including CO, NO, NO2, O3, SO2, PM2.5, PM10, and NH3, which overlap with fields in this dataset.



OpenWeather’s [licensing guide](https://openweathermap.org/guide) says its self-service products use an Open Database License (ODbL) framework. It distinguishes output/Produced Work, for which attribution is required, from an Adapted Database that remains fundamentally weather data. The guide says share-alike conditions can apply when an Adapted Database or service is made available outside the organization. Therefore, **do not assume the combined CSV can be redistributed publicly** solely because the API can be accessed. Confirm the terms attached to the collector’s actual product and account and whether they permit distribution of this derived dataset. This note does not provide a legal determination.



Suggested attribution, subject to the actual OpenWeather terms applicable to the collection:



> Weather and air-quality data provided by OpenWeather: https://openweathermap.org/
> 


### GeoNames



The dataset labels its city selection as `GeoNames cities15000 + countryInfo`. GeoNames’ [download page](https://www.geonames.org/export/) describes the gazetteer and country information downloads. Its [official dump readme](https://download.geonames.org/export/dump/readme.txt) states that the data is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)** and asks for attribution.



Suggested attribution:



> GeoNames geographical data, licensed under CC BY 4.0: https://www.geonames.org/ — licence: https://creativecommons.org/licenses/by/4.0/
> 


The exact GeoNames file versions and download date used for this project are not encoded in the supplied CSV. Record these from the original download or acquisition script if available.



## Collection details to confirm



The source CSV and current notebook do not establish the following; obtain them from the group member who assembled the dataset and fill them in:



- OpenWeather endpoint/product names used for the weather and air-quality fields, request parameters, and whether the observations were retrieved live, historically, or from another source.
  
- The OpenWeather subscription/account plan and applicable terms at the time of collection, including whether those terms permit sharing the derived data or outputs in a public GitHub repository.
  
- The exact GeoNames archive/table names and download date/version. The source label points to `cities15000` and `countryInfo`, but the source files are not included in the repository.
- 
- Collection/acquisition script or manual procedure, re




