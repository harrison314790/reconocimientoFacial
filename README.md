# Reconocimiento Facial con DeepFace

## 📋 Descripción del Proyecto

Este proyecto implementa un sistema de **reconocimiento facial en tiempo real** utilizando la biblioteca DeepFace y OpenCV. El sistema captura video desde la cámara web, identifica rostros y los compara con una imagen de referencia para verificar si pertenecen a la persona esperada.

### Características principales:
- Captura de video en tiempo real desde la cámara web
- Extracción de embeddings faciales usando el modelo Facenet512
- Verificación de identidad comparando rostros
- Indicadores visuales de identificación correcta/incorrecta
- Integración con Supabase para almacenamiento de datos

## 🔧 Requisitos Previos

- **Python 3.10.11** (obligatorio)
- pip (gestor de paquetes de Python)
- Una cámara web funcional
- Una foto de referencia del rostro a reconocer

## 📦 Instalación

### 1. Clonar o descargar el proyecto


### 2. Crear un ambiente virtual
Se recomienda usar un ambiente virtual para aislar las dependencias del proyecto.

**Windows (PowerShell):**
```powershell
python -m venv deepface_env
.\deepface_env\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv deepface_env
deepface_env\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv deepface_env
source deepface_env/bin/activate
```

### 3. Instalar las dependencias
Con el ambiente virtual activado, instala todas las librerías requeridas:

```bash
pip install -r requirements.txt
```

Este comando instalará:
- **numpy**: Librería para computación numérica
- **opencv-python**: Procesamiento de imágenes y video
- **tensorflow**: Framework de machine learning (requerido por DeepFace)
- **deepface**: Librería de reconocimiento facial con modelos preentrenados
- **python-dotenv**: Manejo de variables de entorno

## ⚙️ Configuración

### Crear archivo `.env`
Crea un archivo `.env` en la raíz del proyecto con las siguientes variables de entorno de Supabase:

```env
# Variables de Supabase
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu_clave_api_publica
SUPABASE_DB_PASSWORD=tu_contrasena_db
SUPABASE_SERVICE_ROLE_KEY=tu_clave_service_role
```

**Nota:** Obtén estas credenciales desde tu proyecto en [Supabase](https://supabase.com):
1. Accede a tu proyecto en Supabase
2. Ve a `Settings > API` para obtener la URL y claves
3. Ve a `Database` para obtener las credenciales de conexión

**⚠️ IMPORTANTE:** Nunca compartas tu archivo `.env` públicamente. Agrega `.env` a `.gitignore`.

## 🚀 Uso

Una vez configurado el entorno y las variables de Supabase, ejecuta el script principal:

```bash
python reconocimientoFacial.py
```

El programa:
1. Cargará la imagen de referencia desde `referencia/mi_foto.jpeg`
2. Iniciará la captura de video desde tu cámara web
3. Analizará cada fotograma buscando rostros
4. Mostrará en pantalla si el rostro coincide (verde) o no (rojo)
5. Presiona **Q** para salir del programa

## 📁 Estructura del Proyecto

```
reconocimientoFacial/
├── README.md                      # Este archivo
├── requirements.txt               # Dependencias del proyecto
├── .env                          # Variables de entorno (crear)
├── reconocimientoFacial.py      # Script principal
├── peticiones_supaBase.py        # Módulo de integración con Supabase
├── deepface_env/                 # Ambiente virtual (local)
└── referencia/
    └── mi_foto.jpeg              # Imagen de referencia del rostro
```

## 🐛 Troubleshooting

**Error: "No module named 'cv2'"**
- Asegúrate de activar el ambiente virtual correctamente
- Reinicia después de instalar las dependencias

**Error: "TensorFlow no carga"**
- Si tienes GPU NVIDIA, instala CUDA y cuDNN
- De lo contrario, TensorFlow usará CPU (más lento)

**Error: "Camera not found"**
- Verifica que tu cámara web esté conectada
- Revisa los permisos de acceso a la cámara

**Error: "No se detecta el rostro"**
- Asegúrate de que hay buena iluminación
- Acércate más a la cámara
- Verifica que la imagen de referencia sea clara

## 📝 Notas Adicionales

- El modelo Facenet512 se descargará automáticamente la primera vez que se ejecute
- La verificación de rostros utiliza una distancia euclidiana (por defecto 0.6)
- Se recomienda usar una imagen de referencia de alta calidad

## 👤 Autor

**Harrison314790**

## 📄 Licencia

Este proyecto es de uso personal y educativo.