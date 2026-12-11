# Sistema inteligente de gestión de consultas — starter

Este paquete prepara el entorno de trabajo del Centro Horizonte, una institución ficticia. El equipo construirá el procesador Python y el workflow de n8n que utiliza Gemini para responder consultas con evidencia o derivarlas a revisión humana.

## Por dónde empezar

1. Consulten la consigna oficial y las tareas del proyecto en la plataforma.
2. Consulten los [criterios de evaluación](criterios_evaluacion.md).
3. Comiencen con las tareas de la plataforma y registren las decisiones del equipo. En «Preparar y verificar el entorno», sigan la [guía de inicio](guia_de_inicio.md).
4. Durante el diseño, la implementación y las pruebas, consulten la [especificación técnica](especificacion_tecnica.md).

La plataforma presenta el proyecto y sus tareas. La especificación define el intercambio de datos y los estados; la guía explica cómo preparar y comprobar las herramientas. Este README se actualizará para explicar cómo funciona y cómo se reproduce la solución del equipo.

## Qué incluye el paquete

| Archivo o carpeta | Función |
|---|---|
| `compose.yaml` | Instancia local de n8n con versión fijada y volumen persistente |
| `knowledge/knowledge_base.md` | Documentación sintética del Centro Horizonte |
| `inbox/consulta_*.txt` | Doce consultas públicas de entrada |
| `http_client.py` | Función `call_n8n` para el transporte HTTP |
| `config.example.json` | Configuración local de ejemplo, sin claves |
| `data/.gitkeep` | Carpeta para los archivos de ejecución locales |
| `plantillas/` | Modelos vacíos de diseño, bitácora y pruebas |
| `guia_de_inicio.md` | Preparación, verificaciones del entorno y diagnóstico |
| `especificacion_tecnica.md` | Contrato JSON y política de estados requeridos para implementar y probar |
| `criterios_evaluacion.md` | Rúbrica pública y evidencias evaluadas |

El equipo desarrollará `processor.py` y `workflow.json` siguiendo la consigna de la plataforma y la especificación técnica.

Pueden usar las plantillas de `plantillas/` para crear los documentos de `docs/` al comenzar el primer hito. Si ya escribieron sus documentos, conserven ese trabajo. Las plantillas no son evidencias de trabajo hasta que el equipo las complete.

## Documentación de la solución del equipo

Durante el proyecto, reemplacen esta sección con información concreta:

- Equipo: CodeNexus Integrantes: Sofia Feo, Estefanie Marquisio, Mateo Camejo 
- Construimos un Sistema gestor de consultas en base a las plantillas que nos otorgó el curso, ampliándolo según requerían las tareas. El flujo del sistema es el siguiente:
<img width="745" height="549" alt="Flujo" src="https://github.com/user-attachments/assets/1b452813-ab45-4f43-9973-de32775f2b09" />
Carga de configuración y estado inicial: processor.py lee config.json (URL del webhook, rutas, etc.) y carga el archivo de estado (state.json) si existe, o arranca con un diccionario vacío si aún no fue creado. Si el archivo de estado está corrupto, avisa del error y lo conserva sin sobrescribirlo.

Lectura de inbox/ y filtrado por estado: recorre los archivos .txt de inbox/, toma el nombre sin extensión como id (por ejemplo, consulta_001) y revisa si ya existe en el estado como resolved o needs_review; si es así, la omite. Si no está o figura como error, la prepara para procesar.

Validación previa a red (consulta vacía): si el archivo .txt está vacío o solo contiene espacios, processor.py registra error con un motivo claro y no envía nada a n8n.

Llamada HTTP vía http_client.py: cuando hay una consulta válida pendiente, processor.py llama a call_n8n (definida en http_client.py), enviando una petición POST con {"id": "...", "question": "..."} hacia la URL del webhook de n8n.

Recepción y lectura de documentación en n8n: el nodo Webhook recibe el payload JSON y dispara el flujo. En paralelo o en secuencia, Read/Write Files from Disk lee /files/knowledge/knowledge_base.md y Extract from File convierte el contenido binario en texto para que pueda usarse como expresión dentro del prompt.

Evaluación con Gemini y respuesta: Basic LLM Chain arma el prompt combinando las reglas, el texto completo de knowledge_base.md y los datos de la consulta (id y question), se apoya en Google Gemini Chat Model para generar la clasificación y respuesta/derivación, y Respond to Webhook devuelve el resultado a processor.py.

Validación del contrato y persistencia: processor.py recibe la respuesta desde call_n8n, comprueba que cumpla el contrato JSON (campos obligatorios, tipos, valores permitidos, coincidencia de id y coherencia entre status, answer, reason y sources), actualiza el diccionario de estados y guarda state.json. Si hay fallo de conexión o respuesta inválida, registra error con un motivo comprensible y conserva los resultados anteriores.


## Configuración y ejecución del sistema

Para ejecutar el sistema desde una copia limpia del repositorio, es necesario disponer de Python 3.11 o superior, Docker y Docker Compose. Las instrucciones de instalación se encuentran en la [guía de inicio](guia_de_inicio.md).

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

- Importar el archivo `workflow.json` en n8n.
- Configurar la credencial de Google Gemini mediante una clave API obtenida en Google AI Studio.
- Seleccionar el modelo Gemini 3.5 Flash Lite.
- Publicar el workflow para habilitar el webhook de producción.

Verificar que la documentación institucional esté disponible dentro del contenedor:

```bash
docker compose exec n8n ls -l /files/knowledge/
```

### 4. Configurar el procesador

Si no existe el archivo `config.json`, crearlo utilizando como referencia:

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

Para consultar los resultados almacenados:

```bash
cat data/state.json
```

## Reproducción de las pruebas

Para comprobar la persistencia de los resultados, ejecutar nuevamente el procesador sin eliminar ni modificar el archivo `state.json`.

Las consultas con estado `resolved` o `needs_review` serán omitidas, mientras que las consultas con estado `error` volverán a evaluarse.

Para comprobar el procesamiento de nuevas consultas, incorporar un archivo `.txt` con un identificador único dentro de la carpeta `inbox/` y ejecutar nuevamente el procesador.

Los procedimientos, comandos, resultados obtenidos y problemas encontrados durante la integración se encuentran documentados en el [registro de pruebas](docs/pruebas.md).

Si el contenedor no encuentra el archivo de conocimiento institucional, comprobar su disponibilidad y, si corresponde, recrear el contenedor mediante:

```bash
docker compose up -d --force-recreate
```

Este procedimiento permitió solucionar el problema de acceso a la documentación durante las pruebas de integración.

- Decisiones, resultados y limitaciones, con enlaces a `docs/diseno.md`, `docs/bitacora.md` y `docs/pruebas.md`.
- Presentación y demostración en `presentacion/README.md`.

Antes de entregar, el README debe describir su solución y contener comandos que hayan comprobado.
