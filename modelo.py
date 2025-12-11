import pandas as pd

df_modelo_aviao = pd.read_csv("modelos.csv",sep=";")

print("Colunas encontradas no arquivo:")
print(list(df_modelo_aviao.columns))

df_novo_modelo = [{
  "id": "6",
  "modelo": "Airbus A321neo",
  "companhia":"Azul",
  "capacidade":"240",
  "ano_fabricacao":"2021"
  },
  {
  "id": "7",
  "modelo": "Boeing 747-8 Intercontinental",
  "companhia":"Lufthansa",
  "capacidade":"467",
  "ano_fabricacao":"2016" 
  },
  {
  "id": "8",
  "modelo": "Embraer E195-E2",
  "companhia":"KLM",
  "capacidade":"132",
  "ano_fabricacao":"2020" 
  }]

df_modelo_aviao = pd.concat([df_modelo_aviao, pd.DataFrame(df_novo_modelo)], ignore_index=True)

df_modelo_aviao.to_csv("modelos.csv",sep=";",index=False)

print(df_modelo_aviao)