# 📈 Proyecto: Distribución Normal con Método de Simpson

Este proyecto implementa una solución completa para calcular probabilidades de la Distribución Normal (Gaussiana) mediante el **Método de Simpson** (integración numérica).

El proyecto se divide en dos partes principales: un **Backend (API)** desarrollado con Python/Flask para realizar los cálculos matemáticos precisos, y un **Frontend** moderno construido con Astro para la interfaz de usuario.

## ⚙️ Estructura del Proyecto

```
Próximamente
```

---

## 🐍 Backend: API de Cálculo (Python/Flask)

El backend utiliza la **Regla Compuesta de Simpson** para aproximar la integral de la Función de Densidad de Probabilidad (FDP) de la Distribución Normal Estándar.

### 1\. Instalación y Ejecución

Utiliza `pipenv` para gestionar el entorno virtual:

1.  **Navega** al directorio del backend.
2.  **Instala las dependencias:**
    ```bash
    pipenv install flask numpy flask-cors
    ```
3.  **Activa el entorno virtual:**
    ```bash
    pipenv shell
    ```
4.  **Ejecuta el servidor de Flask:**
    ```bash
    python app.py
    ```
    _El servidor se ejecutará en `http://127.0.0.1:5000`._

### 2\. Endpoints de la API

La API expone dos endpoints principales:

#### A. `/api/z_table` (GET)

- **Descripción:** Genera una tabla completa de probabilidades acumuladas $\Phi(Z) = P(Z \le z)$ utilizando el Método de Simpson.
- **Método:** `GET`
- **Ejemplo de Petición:**
  ```
  GET http://127.0.0.1:5000/api/z_table
  ```
- **Respuesta (fragmento):**
  ```json
  {
  	"0.00": "0.5000",
  	"1.96": "0.9750"
  	// ...
  }
  ```

#### B. `/api/general_probability` (POST)

- **Descripción:** Calcula la probabilidad para cualquier Distribución Normal $N(\mu, \sigma)$, manejando automáticamente límites únicos ($P(X \le x)$ o $P(X \ge x)$) o rangos ($P(x_1 \le X \le x_2)$).
- **Método:** `POST`

| Cálculo                          | JSON Body de Entrada                                            |
| :------------------------------- | :-------------------------------------------------------------- |
| **Límite Único** ($P(X \le 21)$) | `{"mu": 18.7, "sigma": 5.0, "x": 21.0, "type": "less_than"}`    |
| **Límite Único** ($P(X \ge 25)$) | `{"mu": 18.7, "sigma": 5.0, "x": 25.0, "type": "greater_than"}` |
| **Rango** ($P(15 \le X \le 25)$) | `{"mu": 18.7, "sigma": 5.0, "x1": 15.0, "x2": 25.0}`            |

---

## 📊 Lógica Matemática (`normal_calculator.py`)

### 1\. FDP y Constante

La fórmula base de la FDP Normal Estándar ($f(x)$) se utiliza, precalculando la constante $\frac{1}{\sqrt{2\pi}}$ para optimizar la velocidad.

### 2\. Implementación de Simpson

La función `simpsons_rule` aproxima la integral $\int_{a}^{b} f(x) \,dx$ utilizando los coeficientes $4, 2, 4, 2, \dots$ en los puntos intermedios, asegurando que el número de subintervalos $N$ sea par.

### 3\. Estandarización Z

Para los cálculos generales, la fórmula de **puntuación Z** se aplica antes de la integración:
$$Z = \frac{X - \mu}{\sigma}$$
Esto permite que el Método de Simpson solo necesite integrar la FDP Normal Estándar, independientemente de los valores de $\mu$ y $\sigma$.

---

{
"mu": 18.7,
"sigma": 5.0,
"x1": 15.0,
"x2": 25.0
}

{
"mu": 18.7,
"sigma": 5.0,
"x": 25.0,
"type": "greater_than"
}

{
"mu": 18.7,
"sigma": 5.0,
"x": 21.0,
"type": "less_than"
}
