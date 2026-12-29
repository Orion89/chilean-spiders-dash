# Identifica esa araña

![Plotly Dash](https://img.shields.io/badge/Dash-008DE4?style=for-the-badge&logo=plotly&logoColor=white) ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)

App desarrollada con Plotl Dash para servir un clasificador de fotografías de arácnidos de Chile basado en *deep distance metric learning*.

Disponible en: https://spiders-chile.up.railway.app/

## A considerar

* Dash app hosteada en [Railway](https://railway.com/).
* No obtenemos datos de los usuarios ni nos quedamos con las fotografías compartidas.
* El algoritmo fue ajustado usando +15.000 fotografías de sólo 51 **clases**. Este último término se usa aquí en forma general para distintos conceptos taxonómicos: orden, familia, género y especie.
* El modelo entregará un resultado aún cuando las fotografías no correspondan a arácnidos.
* Toda predicción queda limitada al catálogo de clases del entrenamiento.

Las fichas que se muestran en la app fueron elaboradas por el equipo del grupo en Facebook de [Arañas de Chile](https://www.facebook.com/groups/aranasdechile). Los créditos de cada afiche aparecen en la parte inferior de los mismos.

## Qué incluye la app

* Subida de una fotografía (JPG o PNG, hasta 40 MB) por arrastre o selección de archivo.
* Tarjeta de resultado con la clase sugerida y, cuando existe para esa clase, un afiche educativo descargable.
* Las dos fotografías de entrenamiento más cercanas al *embedding* de la consulta, como referencia visual.
* Gráfico de tendencias de búsqueda en Google para Chile, con datos de popularidad relativa en una escala de 0 a 100.
* Acordeón con el catálogo de clases taxonómicas soportadas por el modelo.

## API

La app consume una pequeña API desarrollada con FastAPI para servir el modelo de PyTorch, cuyo código está en https://github.com/Orion89/chilean-spiders-api. Este último servicio corre en Google Cloud (*Cloud Run*).

Endpoints utilizados por la app:

| Endpoint | Método | Uso |
| --- | --- | --- |
| `/get_train_classes/` | GET | Devuelve las clases de entrenamiento. Se consulta al iniciar la app para armar el catálogo de clases. |
| `/upload_img/` | POST | Recibe la fotografía (*multipart*) y devuelve la clase sugerida junto a los índices de las imágenes de entrenamiento más cercanas. |
| `/send_nearest_imgs/` | POST | Recibe esos índices (`imgs_idxs`) y devuelve las fotografías de entrenamiento más cercanas. |

## Modelo

Se ha utilizado un método de *metric learning*, en concreto *deep metric learning*, para obtener predicciones de clases de las fotografías de consulta usando búsqueda por similitud. A grandes rasgos, el grupo de técnicas englobadas bajo el concepto de *distance metric learning* tiene por objetivo producir medidas de distancia específicas para un problema en particular a partir de los datos de entrenamiento. Para el caso específico de *deep metric learning*, se ajusta una red neuronal (denominada *feature extractor*) para producir representaciones vectoriales (*embeddings*) tales que, en el espacio embebido aprendido durante el ajuste, los *embeddings* de instancias pertenecientes a una misma clase estén a menor distancia entre sí que los de clases diferentes. Para un mayor detalle de estas técnicas, [este blog](https://hav4ik.github.io/articles/deep-metric-learning-survey) es una excelente referencia.

Para este caso en particular, se ha utilizado una red *ResNet50* como *feature extractor* con pesos preentrenados, más una serie de capas lineales con funciones de activación entre ellas como cabeceras, con pesos iniciados aleatoriamente. El entrenamiento ajusta los pesos (a los cuales no se les hace *freeze*) usando la función de pérdida *triplet loss* [(Schroff et al. 2015)](https://arxiv.org/abs/1503.03832), usando [esta implementación](https://omoindrot.github.io/triplet-loss) como referencia:

$$\mathcal{L}_{triplet}=max \left(0, \mathcal{D}^{2}_{f_{\theta}}(x_{a}, x_{p}) - \mathcal{D}^{2}_{f_{\theta}}(x_{a}, x_{n}) + \alpha \right)$$

Las nuevas fotografías son preprocesadas y "pasadas" por el *feature extractor* ya ajustado para obtener sus representaciones. Para asignar una clase (de entrenamiento) al nuevo vector se utilizó `NearestNeighbors` del paquete `sklearn.neighbors`, que busca el *embedding* más cercano al vector de consulta y le asigna la clase del vecino más cercano. También se hicieron pruebas con motores de *similarity search* tales como [**Qdrant**](https://qdrant.tech/). Sin embargo, al tratarse de relativamente pocos datos de entrenamiento (aproximadamente 15.000 ejemplos), la implementación de [**Scikit-learn**](https://scikit-learn.org/stable/modules/neighbors.html) resultó sencilla y rápida.

## Autor

Proyecto académico de Leonardo Molina V. (2023). [GitHub](https://github.com/Orion89) · [LinkedIn](https://www.linkedin.com/in/leonardo-molina-v-68a601183/)

El autor no se hace responsable del mal uso del contenido o predicciones.