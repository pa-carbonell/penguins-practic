# Classificador de pingüins de l'arxipèlag Palmer

Quatre models predictius que classifiquen pingüins (Adelie, Chinstrap o Gentoo) a partir de l'illa, el sexe, la longitud i la profunditat del bec, la longitud de l'aleta i la massa corporal, servits amb una API Flask.

## Models

| Nom a la URL | Model | Exactitud (test) |
|---|---|---|
| `lr` | Regressió logística | 1.000 |
| `svm` | SVM | 1.000 |
| `tree` | Arbre de decisió | 1.000 |
| `knn` | KNN | 0.985 |

El conjunt de prova té 67 pingüins (el 20 % de les dades).

## Estructura

- `notebooks/penguins.ipynb`: Càrrega i preparació de les dades i entrenament dels quatre models predictius, inclòs el guardat d'arxius binaris amb la llibreria pickle
- `notebooks/client.ipynb`: Client que envia peticions al servidor amb la llibreria `requests` i mostra les respostes
- `penguins_predict_service.py`: Funció per classificar un pingüí emprant un model concret
- `penguins_predict_app.py`: API Flask per poder realitzar les prediccions al servidor
- `models/`: Ruta on es guarden els arxius .pck de cada model, juntament amb el `DictVectorizer` i l'`StandardScaler` necessaris per preparar les dades
- `environment.yml`: Entorn Conda amb els paquets emprats, exportat des de Windows

## Com executar-lo

```
conda env create -f environment.yml
conda activate penguins-practic
python penguins_predict_app.py
```

Amb el servidor en marxa, executau `notebooks/client.ipynb`.
