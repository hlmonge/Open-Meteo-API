import streamlit as st
import plotly.express as px

from open_meteo_api import obtener_temperatura

st.set_page_config(page_title="Dashboard", page_icon="🌤", layout="wide")

st.title("🌤 Dashboard Meteorológico - Henry Luis Monge")
st.header("Aplicacion que consume la API Open-Meteo.- Honduas", divider="rainbow")
st.write("Esta es uplicacion de ejemplo que consume la API Open-Meteo para obtener datos de temperatura.")

menu = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Consultar Temperatura"
    ]
)

if menu == "Inicio":

    st.info("""
### Tecnologías utilizadas

- Python
- Streamlit
- Open-Meteo API
- Pandas
- Plotly
""")

elif menu == "Consultar Temperatura":
    st.subheader("Consumir API externa")
    st.write("API utilizada")
    st.code("https://api.open-meteo.com/v1/forecast?latitude=15&longitude=-86.5&hourly=temperature_2m")
    

    if st.button("Consultar API"):

        df = obtener_temperatura()

        if df is not None:

            st.success("Datos obtenidos correctamente")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Temperatura actual",
                f"{df.iloc[0]['Temperatura (°C)']} °C"
            )

            col2.metric(
                "Temperatura máxima",
                f"{df['Temperatura (°C)'].max()} °C"
            )

            col3.metric(
                "Temperatura mínima",
                f"{df['Temperatura (°C)'].min()} °C"
            )

            st.markdown("---")

            st.subheader("Pronóstico horario")

            st.dataframe(
                df,
                use_container_width=True
            )

            st.markdown("---")

            st.subheader("Gráfico de temperatura")

            fig = px.line(
                df,
                x="Fecha y Hora",
                y="Temperatura (°C)",
                markers=True,
                title="Temperatura por hora",
            )

            fig.update_layout(
                xaxis_title="Fecha",
                yaxis_title="Temperatura (°C)",
                hovermode="x unified",
                template="plotly_dark",
                height=600
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.error("No fue posible consultar la API.")