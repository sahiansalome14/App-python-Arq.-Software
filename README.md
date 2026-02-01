#  Aplicación Django + MySQL (Registro de Nombres)

Pequeña aplicación desarrollada en **Python con Django** que permite **solicitar un nombre al usuario desde una interfaz web y guardarlo en una base de datos MySQL**.

---

## Tecnologías utilizadas

* **Python 3.11**
* **Django 5.2**
* **MySQL**
* **mysqlclient**
* **python-dotenv** (para variables de entorno)
* **Anaconda** (gestión de entorno)

---

##  Prerrequisitos

- Python 3.11
- MySQL Server instalado y en ejecución
- Anaconda (opcional, para gestión del entorno)
- Git



## ⚙️ Configuración del entorno

### 1. Clonar el repositorio

```bash
git clone https://github.com/sahiansalome14/App-python-Arq.-Software.git
cd App-python-Arq.-Software

```

### 2️. Crear y activar entorno con Anaconda

```bash
conda create -n python_app python=3.11
conda activate python_app
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Variables de entorno

Crear un archivo `.env` en la raíz del proyecto basado en `.env.example`:

```env
DB_NAME=usuarios_db
DB_USER=root
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=tu_secret_key
```

---

## 5. Base de datos

Crear la base de datos en MySQL:

```sql
CREATE DATABASE usuarios_db;
```

Luego ejecutar las migraciones:

```bash
python manage.py makemigrations
python manage.py migrate

```

---

## 6. Ejecutar la aplicación

```bash
python manage.py runserver
```

Abrir en el navegador:

```
http://127.0.0.1:8000/
```

---

##  7. Seguridad

* `SECRET_KEY` y credenciales fuera del repositorio

---
