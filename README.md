# Sistema inteligente de gestión de consultas


En este repositorio se encuentra nuestro proyecto final del curso de UTEC "Desarrollo de Soluciones Digitales con IA"
- Equipo: CodeNexus
- Integrantes: Sofia Feo, Estefanie Marquisio, Mateo Camejo 
## Qué incluye el repositorio

| Archivo o carpeta | Función |
|---|---|
| [`processor.py`](processor.py) | Procesador y punto de entrada de las consultas |
| [`compose.yaml`](compose.yaml) | Instancia local de n8n con versión fijada y volumen persistente |
| [`knowledge/knowledge_base.md`](knowledge/knowledge_base.md) | Documentación sintética del Centro Horizonte |
| [`inbox/consulta_*.txt`](inbox/consulta_*.txt) | Trece consultas públicas de entrada |
| [`http_client.py`](http_client.py) | Función `call_n8n` para el transporte HTTP |
| [`config.json`](config.json) | Configuración local, sin claves |
| [`presentacion/README.md`](presentacion/README.md) | Enlace a la presentación |
| [`workflow.json`](workflow.json) | Flujo de n8n listo para importar |
| [`docs/diseno.md`](docs/diseno.md) | Diseño de soluciones |
| [`docs/bitacora.md`](docs/bitacora.md) | Registro del trabajo |
| [`docs/pruebas.md`](docs/pruebas.md) | Registro de pruebas del sistema y resultados |

## Documentación del sistema

- Construimos un Sistema gestor de consultas en base a las plantillas que nos otorgó el curso, ampliándolo según requerían las tareas.
  Para visualizar de mejor manera el flujo de datos del sistema, se adjuntaran a continuación 2 imágenes.
  Primero, el diagrama de flujo en sí, en macro-escala.
<img width="1005" height="369" alt="image" src="https://github.com/user-attachments/assets/6752d0d9-10a0-47c8-95e2-8e7099a46f6b" />
  Segundo, el flujo de trabajo visto desde n8n
<img width="2726" height="1072" alt="image" src="https://github.com/user-attachments/assets/854db256-889f-4d13-857a-3c87608dc3ff" />

Markdown
- **Carga de configuración y estado inicial:** [processor.py](processor.py) lee [config.json](config.json) (URL del webhook, rutas, etc.) y carga el archivo de estado (`state.json`) si existe, o arranca con un diccionario vacío si aún no fue creado. Si el archivo de estado está corrupto, avisa del error y lo conserva sin sobrescribirlo.

- **Lectura de `inbox/` y filtrado por estado:** recorre los archivos `.txt` de `inbox/`, toma el nombre sin extensión como `id` (por ejemplo, `consulta_001`) y revisa si ya existe en el estado como `resolved` o `needs_review`; si es así, la omite. Si no está o figura como `error`, la prepara para procesar.

- **Validación previa a red (consulta vacía):** si el archivo `.txt` está vacío o solo contiene espacios, [`processor.py`](processor.py) registra error con un motivo claro y no envía nada a n8n.

- **Llamada HTTP vía [`http_client.py`](http_client.py):** cuando hay una consulta válida pendiente, [`processor.py`](processor.py) llama a `call_n8n` (definida en [`http_client.py`](http_client.py)), enviando una petición `POST` con `{"id": "...", "question": "..."}` hacia la URL del webhook de n8n.

- **Recepción, detección de idioma y lectura de documentación:** en n8n el nodo `Webhook` recibe la petición `POST` en `/consultas` y dispara el flujo. Detect Language (apoyado en `Google Gemini Chat Model` con `gemini-3.5-flash-lite`) identifica el idioma de la consulta devolviendo su código ISO 639-1 (por defecto `es`), luego `Read/Write Files from Disk` lee `/files/knowledge/knowledge_base.md` y `Extract from File` extrae su contenido como texto para usarlo en el prompt.

- **Evaluación con Gemini, bifurcación y respuesta — `Basic LLM Chain` (con `Google Gemini Chat Model2`):** arma el prompt con las 17 reglas, el texto extraído de [knowledge_base.md](knowledge/knowledge_base.md) (`{{ $json.data }}`) y los datos de la consulta (`id` y `question`) para generar el JSON de clasificación y respuesta/derivación (`id`, `category`, `status`, `answer`, `reason` y `sources`). Luego el nodo `If` comprueba si el idioma detectado es distinto de `es`: si es `true`, pasa por `Translate Response` (con `Google Gemini Chat Model1`) para traducir únicamente el texto de `answer` o `reason` (según corresponda); si es `false`, va directo a `Respond to Webhook`, que arma el JSON final (insertando la traducción si hubo) y lo devuelve a [processor.py](processor.py).

- **Validación del contrato y persistencia:** [processor.py](processor.py) recibe la respuesta desde `call_n8n`, comprueba que cumpla el contrato JSON (campos obligatorios, tipos, valores permitidos, coincidencia de `id` y coherencia entre `status`, `answer`, `reason` y `sources`), actualiza el diccionario de estados y guarda `state.json`. Si hay fallo de conexión o respuesta inválida, registra error con un motivo comprensible y conserva los resultados anteriores.


## Configuración y ejecución del sistema

Para ejecutar el sistema desde una copia limpia del repositorio, es necesario disponer de Python 3.11 o superior, Docker y Docker Compose.

### 1. Descargar el repositorio

```bash
git clone https://github.com/Mateeo2007/Gestor-de-consultas.git
cd Gestor-de-consultas
```

### 2. Iniciar n8n

```bash
docker compose up -d
docker compose ps
```

Comprobar que el contenedor se encuentre en estado `healthy` y acceder a n8n desde el navegador:

http://localhost:5678

### 3. Configurar el workflow

- Importar el archivo [`workflow.json`](workflow.json) en n8n.
- Configurar la credencial de Google Gemini mediante una clave API obtenida en Google AI Studio.
- Seleccionar el modelo Gemini 3.5 Flash Lite.
- Publicar el workflow para habilitar el webhook de producción.

Verificar que la documentación institucional esté disponible dentro del contenedor:

```bash
docker compose exec n8n ls -l /files/knowledge/
```

### 4. Configurar el procesador

Si no existe el archivo [`config.json`](config.json), crearlo utilizando como referencia:

```bash
cp config.example.json config.json
```

Comprobar que contenga la siguiente configuración:

```json
{
  "webhook_url": "http://127.0.0.1:5678/webhook/consultas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

### 5. Ejecutar el sistema

Desde la carpeta principal del proyecto, ejecutar:

```bash
python3.12 processor.py
```

El comando anterior corresponde a la versión de Python utilizada durante las pruebas. Si el entorno dispone de otra versión compatible, utilizar el comando correspondiente.

Para consultar los resultados almacenados (en caso de existir):

```bash
cat data/state.json
```

## Reproducción de las pruebas

Para comprobar la persistencia de los resultados, ejecutar nuevamente el procesador sin eliminar ni modificar el archivo `state.json`.

Las consultas con estado `resolved` o `needs_review` serán omitidas, mientras que las consultas con estado `error` volverán a evaluarse.

Para comprobar el procesamiento de nuevas consultas, incorporar un archivo `.txt` con un identificador único dentro de la carpeta `inbox/` y ejecutar nuevamente el [procesador](processor.py).

Los procedimientos, comandos, resultados obtenidos y problemas encontrados durante la integración se encuentran documentados en el [registro de pruebas](docs/pruebas.md).

Si el contenedor no encuentra el archivo de conocimiento institucional, comprobar su disponibilidad y, si corresponde, recrear el contenedor mediante:

```bash
docker compose up -d --force-recreate
```

Este procedimiento permitió solucionar el problema de acceso a la documentación durante las pruebas de integración.

## Limitaciones conocidas
**Inmutabilidad de estados ya cerrados (resolved / needs_review)**: una vez que un id queda en resolved o needs_review, se omite en futuras ejecuciones. Si cambia knowledge_base.md o se edita el .txt con el mismo id, no se reprocesa automáticamente salvo que se intervenga el estado.

**Dependencia de la documentación completa en el prompt y de la API externa**: al no usar búsqueda indexada/RAG y apoyarse en Gemini API y n8n local, la latencia, el tamaño del contexto y las cuotas/disponibilidad del servicio condicionan el procesamiento. Además, al usar varias conexiones a Gemini dentro de n8n debido al soporte multilenguaje, el modelo se satura rápidamente. La solución fue añadir un retraso entre cada consulta para que esta saturación no ocurra, pero el límite consiste en que el análisis de cada consulta no es instantáneo como si podría serlo con una herramienta mejor.
