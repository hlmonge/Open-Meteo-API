import requests
import pandas as pd

API_URL = "https://api.open-meteo.com/v1/forecast?latitude=15&longitude=-86.5&hourly=temperature_2m"


def obtener_temperatura():

    try:

        response = requests.get(API_URL)

        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(
            {
                "Fecha y Hora": data["hourly"]["time"],
                "Temperatura (°C)": data["hourly"]["temperature_2m"],
            }
        )

        df["Fecha y Hora"] = pd.to_datetime(df["Fecha y Hora"])

        return df

    except Exception as e:

        print(e)

        return None