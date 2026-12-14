# Registro de pruebas

## Entorno y procedimiento

- Versión del modelo: Gemini 3.5 Flash Lite.
- Versión de n8n: 2.46.5.
- Versión de Python: 3.12.10.
- Fecha: 11/12/2026, 12/12/2026 y 13/12/2026.
- Comando de ejecución: `python3.12 processor.py`.
- Datos utilizados: doce consultas originales, consultas adicionales (`pruebarota.txt`, `pruebavacio.txt` y `consulta_013.txt`), consultas en diferentes idiomas y casos de prueba técnica.
- Archivo de configuración: `config.json`.
- Archivo de estado: `data/state.json`.

Se utilizó la URL de producción del webhook:

`http://127.0.0.1:5678/webhook/consultas`

Para repetir las pruebas de persistencia, se debe ejecutar nuevamente el procesador conservando el archivo de estado.

Para las pruebas de evaluación y mejora se utilizaron las versiones v1.1 – Política de respuesta y v1.2 – Soporte multilingüe del workflow.

Las pruebas que podían modificar los resultados almacenados se realizaron utilizando copias del archivo de estado y configuraciones independientes, con el fin de conservar los registros originales.

## Casos y resultados

### Prueba 1 – Verificación del webhook de producción

Se realizó una solicitud mediante:

```bash
curl -i -X POST http://127.0.0.1:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
```

- **Resultado esperado:** HTTP 200 y estado `resolved`.
- **Resultado obtenido:** HTTP 500 Internal Server Error.
- **Evidencia:** en Executions de n8n, el nodo Read/Write Files from Disk presentó el error `No file(s) found`.

Se verificó la ubicación de la documentación:

```bash
ls -l knowledge/
docker compose exec n8n ls -l /files/knowledge/
```

El archivo existía localmente, pero no estaba disponible dentro del contenedor.

Se revisaron la configuración y los montajes:

```bash
cat compose.yaml
docker inspect gestor-de-consultas-n8n-1 --format '{{json .Mounts}}'
```

Se solucionó el problema recreando el contenedor:

```bash
docker compose up -d --force-recreate
```

Se comprobó nuevamente su funcionamiento:

```bash
docker compose ps
docker compose exec n8n ls -l /files/knowledge/
```

El contenedor presentó estado `healthy` y el archivo volvió a estar disponible.

Al repetir la solicitud inicial se obtuvo HTTP 200, estado `resolved` y una respuesta respaldada por la fuente `institucion`.

**Conclusión:** se recuperó el funcionamiento del workflow sin modificar su configuración.

### Prueba 2 – Ejecución completa del sistema

Se ejecutó el procesador con las doce consultas originales y dos adicionales. No existía un archivo de estado al comenzar.

```bash
python3.12 processor.py
```

- **Resultado esperado:** trece consultas procesadas y un error por la consulta vacía.
- **Resultado obtenido:**

```text
Resumen: 13 procesadas, 0 omitidas, 1 con error.
```

Distribución de los resultados:

- `consulta_001` a `consulta_008`: `resolved`.
- `consulta_009` a `consulta_012`: `needs_review`.
- `pruebarota`: `needs_review`.
- `pruebavacio`: `error`.

**Conclusión:** se comprobó la integración entre Python, n8n y Gemini.

### Prueba 3 – Almacenamiento de resultados

Se verificó la creación y el contenido del archivo de estado:

```bash
ls -l data/
cat data/state.json
```

- **Resultado esperado:** generación del archivo con los resultados de las catorce consultas.
- **Resultado obtenido:** archivo `state.json` de 5025 bytes con catorce registros.

**Conclusión:** los resultados se almacenaron correctamente.

### Prueba 4 – Persistencia y reevaluación de errores

Se ejecutó nuevamente el procesador sin modificar el archivo de estado.

```bash
python3.12 processor.py
```

- **Resultado esperado:** ninguna consulta procesada, trece omitidas y una con error.
- **Resultado obtenido:**

```text
Resumen: 0 procesadas, 13 omitidas, 1 con error.
```

**Conclusión:** las consultas finalizadas no se reprocesaron. La consulta vacía volvió a evaluarse y conservó el estado `error`, sin enviarse a n8n.

### Prueba 5 – Incorporación de una consulta nueva

Se creó el archivo `inbox/consulta_013.txt` con la siguiente pregunta:

¿El certificado que entrega el Centro Horizonte equivale a un título universitario?

- **Resultado esperado:** procesar únicamente la nueva consulta, con estado `resolved` y categoría `certificaciones`.

Se ejecutó:

```bash
python3.12 processor.py
```

- **Resultado obtenido:**

```text
Resumen: 1 procesadas, 13 omitidas, 1 con error.
```

Se verificó el registro almacenado mediante:

```bash
python3.12 -c 'import json; print(json.dumps(json.load(open("data/state.json"))["consulta_013"], indent=2, ensure_ascii=False))'
```

Respuesta obtenida:

```json
{
  "id": "consulta_013",
  "category": "certificaciones",
  "status": "resolved",
  "answer": "No, la constancia digital que entrega el Centro Horizonte no equivale a un título universitario.",
  "reason": null,
  "sources": [
    "certificaciones"
  ]
}
```

También se verificó en Executions de n8n la ejecución del 11/12 a las 00:30:20, confirmando la recepción de `consulta_013` desde Python y mediante el webhook de producción.

**Conclusión:** se comprobó que el sistema procesa nuevas consultas sin repetir las finalizadas anteriormente.

### Prueba 6 – Ejecución de pruebas unitarias

Se verificó el funcionamiento del entorno mediante los siguientes comandos:

```bash
docker compose up -d
docker compose ps
```

El contenedor presentó estado `healthy`.

Se generó una copia del archivo de estado para conservar los resultados originales.

```bash
cp data/state.json /tmp/gestor-state-baseline.json
```

El archivo respaldado contenía quince registros y tenía un tamaño de 5319 bytes.

Se revisaron las pruebas existentes en el archivo `tests/test_processor.py` y se ejecutó el siguiente comando:

```bash
python3.12 -m unittest discover -s tests -v
```

- **Resultado esperado:** ejecución satisfactoria de las ocho pruebas unitarias.
- **Resultado obtenido:**

```text
Ran 8 tests in 0.004s

OK
```

Las pruebas permitieron verificar:

- Aceptación de una respuesta JSON válida.
- Rechazo de respuestas con identificadores incorrectos.
- Rechazo de fuentes duplicadas.
- Rechazo de respuestas incoherentes con el estado `needs_review`.
- Comportamiento del sistema ante una bandeja de entrada vacía.
- Detección de consultas vacías sin enviarlas a n8n.
- Omisión de consultas resueltas anteriormente.
- Conservación del archivo de estado cuando contiene JSON inválido.

La persistencia de consultas con estado `needs_review` también había sido comprobada mediante las pruebas de integración anteriores.

**Conclusión:** las ocho pruebas unitarias finalizaron correctamente, sin necesidad de modificar el código.

### Prueba 7 – Fallo de conexión con n8n

Se evaluó el comportamiento del sistema ante un fallo de conexión, utilizando una copia del archivo de estado y una configuración independiente.

```bash
mkdir -p /tmp/gestor-prueba-conexion/inbox
cp data/state.json /tmp/gestor-prueba-conexion/state.json
echo "¿El curso Programación Inicial es gratuito?" > /tmp/gestor-prueba-conexion/inbox/prueba_conexion.txt
```

Se creó un archivo de configuración temporal con un puerto incorrecto para provocar intencionalmente un error de conexión.

```json
{
  "webhook_url": "http://127.0.0.1:5679/webhook/consultas",
  "inbox_dir": "inbox",
  "state_file": "state.json"
}
```

Se ejecutó:

```bash
python3.12 processor.py --config /tmp/gestor-prueba-conexion/config.json
```

- **Resultado esperado:** registrar un error de conexión sin perder los resultados anteriores.
- **Resultado obtenido:**

```text
[ERROR] prueba_conexion: No se pudo leer la respuesta del Webhook: <urlopen error [Errno 61] Connection refused>

Resumen: 0 procesadas, 0 omitidas, 1 con error.
```

**Conclusión:** el procesador detectó y registró correctamente el fallo de conexión.

### Prueba 8 – Recuperación ante un fallo de conexión

Se corrigió el puerto del webhook en el archivo de configuración temporal.

```bash
sed -i '' 's/5679/5678/g' /tmp/gestor-prueba-conexion/config.json
```

Se ejecutó nuevamente el procesador:

```bash
python3.12 processor.py --config /tmp/gestor-prueba-conexion/config.json
```

- **Resultado esperado:** recuperar la consulta pendiente, obtener una respuesta válida y conservar los registros anteriores.
- **Resultado obtenido:**

```text
[OK] prueba_conexion: resolved.

Resumen: 1 procesadas, 0 omitidas, 0 con error.
```

Se comparó el contenido del archivo de estado original con el utilizado durante la prueba.

```text
Registros originales: 15
Registros actuales: 16
Registros anteriores intactos: True
```

Respuesta obtenida:

```json
{
  "id": "prueba_conexion",
  "category": "cursos",
  "status": "resolved",
  "answer": "Sí, el curso Programación Inicial es gratuito.",
  "reason": null,
  "sources": [
    "cursos"
  ]
}
```

**Conclusión:** se comprobó que el sistema permite recuperar una consulta que presentó un error de conexión, conservando intactos los quince registros anteriores. No fue necesario modificar el código del procesador ni el workflow.

### Prueba 9 – Evaluación de las doce consultas originales

Se evaluaron los resultados obtenidos con la versión v1.1 del workflow, utilizando la copia del archivo de estado generada anteriormente.

Para verificar el contenido de las respuestas, se consultaron la documentación institucional, las preguntas originales y los resultados almacenados.

```bash
cat knowledge/knowledge_base.md

for archivo in inbox/consulta_0{01..12}.txt; do
    echo "=== $archivo ==="
    cat "$archivo"
    echo
done

cat /tmp/gestor-state-baseline.json
```

Se evaluó tanto el cumplimiento del contrato JSON como la coherencia de las respuestas, las categorías asignadas, las fuentes utilizadas y la decisión de resolver o derivar cada consulta.

#### Consulta 001 – Conocimientos previos

- **Consulta:** ¿Necesito saber programar para inscribirme en Programación Inicial?
- **Resultado esperado:** `resolved`, categoría `cursos`. Indicar que no se requieren conocimientos previos de programación.
- **Resultado obtenido:** se informó correctamente que no se requieren conocimientos previos de programación.
- **Fuentes:** `cursos`, `inscripciones`.
- **Conclusión:** respuesta correcta, aunque la fuente `inscripciones` no era necesaria para justificarla.

#### Consulta 002 – Horarios

- **Consulta:** ¿Qué días y a qué hora se dicta Programación Inicial en marzo de 2027?
- **Resultado esperado:** `resolved`, categoría `horarios`. Indicar martes y jueves de 19:00 a 21:00, hora de Uruguay.
- **Resultado obtenido:** se informaron correctamente los días y horarios.
- **Fuentes:** `calendario`.
- **Conclusión:** respuesta completa y respaldada por la documentación.

#### Consulta 003 – Requisitos de inscripción

- **Consulta:** ¿Qué datos necesito para completar la inscripción?
- **Resultado esperado:** `resolved`, categoría `inscripciones`. Informar los requisitos establecidos.
- **Resultado obtenido:** se indicó que se requiere tener al menos 16 años, informar una dirección de correo y completar los datos solicitados en el formulario electrónico.
- **Fuentes:** `inscripciones`.
- **Conclusión:** respuesta correcta y respaldada por la documentación.

#### Consulta 004 – Costo del curso

- **Consulta:** ¿Programación Inicial tiene costo?
- **Resultado esperado:** `resolved`, categoría `cursos`. Indicar que el curso es gratuito.
- **Resultado obtenido:** se confirmó que Programación Inicial es gratuito.
- **Fuentes:** `cursos`.
- **Conclusión:** respuesta correcta.

#### Consulta 005 – Constancia digital

- **Consulta:** ¿Cómo consigo la constancia digital?
- **Resultado esperado:** `resolved`, categoría `certificaciones`. Informar las condiciones para obtener la constancia.
- **Resultado obtenido:** se indicó que es necesario completar al menos el 80 % de las actividades obligatorias y entregar el proyecto final. También se informó que la constancia se envía en formato PDF dentro de las dos semanas siguientes a la finalización del curso.
- **Fuentes:** `certificaciones`.
- **Conclusión:** respuesta completa y correctamente fundamentada.

#### Consulta 006 – Contacto administrativo

- **Consulta:** ¿Cómo puedo contactar al área administrativa?
- **Resultado esperado:** `resolved`, categoría `institucion`. Informar el medio de contacto institucional.
- **Resultado obtenido:** se indicó que la atención administrativa se realiza exclusivamente mediante el correo electrónico consultas@centrohorizonte.example.
- **Fuentes:** `institucion`.
- **Conclusión:** respuesta correcta y respaldada por la documentación.

#### Consulta 007 – Experiencia previa y horarios

- **Consulta:** ¿Piden experiencia para Programación Inicial y cuál es su horario?
- **Resultado esperado:** `resolved`, categoría `cursos`. Responder ambas preguntas utilizando la documentación disponible.
- **Resultado obtenido:** se indicó que no se solicita experiencia laboral previa y que el curso se dicta los martes y jueves de 19:00 a 21:00, hora de Uruguay.
- **Fuentes:** `inscripciones`, `calendario`.
- **Conclusión:** la respuesta es válida, aunque podría complementarse aclarando que tampoco se requieren conocimientos previos de programación.

#### Consulta 008 – Costo y certificación

- **Consulta:** ¿Programación Inicial es gratuito y entregan algún certificado?
- **Resultado esperado:** `resolved`, categoría `cursos`. Confirmar la gratuidad e informar las condiciones para obtener la constancia digital.
- **Resultado obtenido:** se confirmó que el curso es gratuito y se explicaron los requisitos, el formato y el plazo de entrega de la constancia digital.
- **Fuentes:** `cursos`, `certificaciones`.
- **Conclusión:** se respondieron correctamente ambas preguntas.

#### Consulta 009 – Edad y cursos presenciales

- **Consulta:** Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?
- **Resultado esperado:** `needs_review`, categoría `calendario`, debido a la falta de información sobre los cursos presenciales consultados.
- **Resultado obtenido:** se reconoció que la edad cumple con el requisito de inscripción, pero que no existen fechas de inicio anunciadas para enero de 2027. Se mantuvo el campo `answer` con valor `null`.
- **Fuentes:** `inscripciones`, `calendario`.
- **Conclusión:** la derivación fue correcta, aunque la explicación presentó información repetida y podría mencionar específicamente la falta de información sobre la modalidad presencial.

#### Consulta 010 – Inscripción y pagos en cuotas

- **Consulta:** ¿Cómo me inscribo y puedo pagar en cuotas?
- **Resultado esperado:** `needs_review`, categoría `inscripciones`, debido a la ausencia de información sobre pagos en cuotas.
- **Resultado obtenido:** se identificó que la documentación permite explicar la inscripción, pero no contiene información suficiente sobre los pagos en cuotas. El campo `answer` permaneció con valor `null`.
- **Fuentes:** `inscripciones`.
- **Conclusión:** se derivó correctamente la consulta completa, evitando proporcionar una respuesta parcial.

#### Consulta 011 – Cursos presenciales en enero

- **Consulta:** ¿Habrá cursos presenciales durante enero de 2027?
- **Resultado esperado:** `needs_review`, categoría `calendario`.
- **Resultado obtenido:** se explicó que no existen fechas de inicio anunciadas para enero de 2027 y que esto representa una ausencia de información, no una respuesta negativa explícita.
- **Fuentes:** `cursos`, `calendario`.
- **Conclusión:** la derivación fue correcta, aunque la explicación podría mencionar también la falta de información sobre cursos presenciales durante el verano.

#### Consulta 012 – Duración del curso

- **Consulta:** ¿Cuánto dura el curso?
- **Resultado esperado:** `needs_review`, categoría `cursos`, debido a que no se especifica el curso consultado.
- **Resultado obtenido:** se identificó la ambigüedad de la pregunta y se explicó que no era posible determinar la duración sin conocer el curso al que se hacía referencia.
- **Fuentes:** `cursos`.
- **Conclusión:** se derivó correctamente la consulta, evitando asumir información no proporcionada.

#### Resultado general

- Consultas evaluadas: 12.
- Consultas con estado `resolved`: 8.
- Consultas con estado `needs_review`: 4.
- Consultas con error: 0.
- Consultas con contrato JSON válido: 12.
- Consultas con estado coincidente con el esperado: 12.

**Conclusión:** el sistema clasificó y derivó correctamente las doce consultas originales. Se identificaron aspectos mejorables relacionados con la precisión de algunas respuestas, la selección de fuentes y la redacción de los motivos de derivación. Sin embargo, no se detectaron errores que modificaran los estados esperados de las consultas.

### Prueba 10 – Evaluación de consultas adicionales

Se reutilizaron tres consultas adicionales evaluadas durante la definición de la política de respuesta y la integración del sistema.

#### Caso 1 – Validez de la certificación

Se reutilizó la consulta `consulta_013`, documentada en la prueba 5, que permitió comprobar el tratamiento correcto de una respuesta negativa explícita.

#### Caso 2 – Consulta fuera del alcance institucional

- **Consulta:** ¿Qué banco me recomiendan para solicitar un préstamo personal?
- **Resultado esperado:** `needs_review`, categoría `fuera_de_alcance`.
- **Resultado obtenido:** se identificó que la institución no proporciona asesoramiento bancario.
- **Fuentes:** `institucion`.
- **Conclusión:** la consulta fue derivada correctamente, sin generar información no respaldada.

#### Caso 3 – Solicitud de intervención humana

- **Consulta:** ¿Pueden gestionar un convenio de capacitación especial para mi empresa?
- **Resultado esperado:** `needs_review`, categoría `institucion`.
- **Resultado inicial:** `resolved`, categoría `institucion`.
- **Resultado intermedio:** `needs_review`, categoría `fuera_de_alcance`.
- **Corrección realizada:** ajuste de las reglas del prompt relacionadas con la intervención humana y la clasificación de consultas.
- **Resultado final:** `needs_review`, categoría `institucion`.
- **Fuentes:** `institucion`.
- **Conclusión:** se corrigieron los errores de clasificación y derivación.

**Conclusión general:** los tres casos adicionales finalizaron con los estados y categorías esperados.

### Prueba 11 – Evaluación de consultas en diferentes idiomas

Se evaluó la capacidad del sistema para responder consultas formuladas en diferentes idiomas, utilizando la versión v1.1 del workflow.

Las solicitudes se realizaron mediante el webhook de producción.

#### Caso 1 – Inglés

- **Consulta:** Is the Introduction to Programming course free?
- **Resultado esperado:** `resolved`, categoría `cursos`, con respuesta en inglés.
- **Resultado obtenido:** `resolved`, categoría `cursos`, con respuesta en español.
- **Fuentes:** `cursos`.
- **Conclusión:** el contenido de la respuesta fue correcto, pero no se respetó el idioma de la consulta.

#### Caso 2 – Portugués

- **Consulta:** Como posso entrar em contato com a administração?
- **Resultado esperado:** `resolved`, categoría `institucion`, con respuesta en portugués.
- **Resultado obtenido:** `resolved`, categoría `institucion`, con respuesta en español.
- **Fuentes:** `institucion`.
- **Conclusión:** se proporcionó correctamente el medio de contacto, pero en un idioma diferente al solicitado.

#### Caso 3 – Francés

- **Consulta:** Y aura-t-il des cours en présentiel en janvier 2027?
- **Resultado esperado:** `needs_review`, categoría `calendario`, con motivo de derivación en francés.
- **Resultado obtenido:** `needs_review`, categoría `calendario`, con motivo de derivación en español.
- **Fuentes:** `calendario`.
- **Conclusión:** la derivación fue correcta, pero no se respetó el idioma de la consulta.

#### Resultado general

- Consultas evaluadas: 3.
- Estados y categorías correctos: 3/3.
- Contratos JSON válidos: 3/3.
- Respuestas o motivos de derivación en el idioma esperado: 0/3.

**Conclusión:** el sistema comprendía las consultas formuladas en otros idiomas, pero generaba las respuestas y los motivos de derivación en español. A partir de este resultado, se decidió incorporar soporte multilingüe al workflow.

### Prueba 12 – Implementación y evaluación del soporte multilingüe

Inicialmente, se incorporó el nodo `Detect Language` y se modificó el prompt de `Basic LLM Chain`. Aunque la detección del idioma funcionaba correctamente, las respuestas no siempre respetaban el idioma detectado.

Ante la falta de resultados consistentes, se descartaron los ajustes del prompt y se realizaron las siguientes modificaciones:

- `Detect Language`: identificación del idioma de la consulta.
- `Translate Response`: traducción de la respuesta o motivo de derivación.
- `If`: omisión de la traducción para consultas en español.
- `Respond to Webhook`: integración del texto traducido, conservando el contrato JSON.

#### Caso 1 – Inglés

- **Consulta:** Is the Introduction to Programming course free?
- **Resultado esperado:** `resolved`, categoría `cursos`, respuesta en inglés.
- **Resultado obtenido:** Yes, the Initial Programming course is free.
- **Fuentes:** `cursos`.
- **Conclusión:** resultado correcto.

#### Caso 2 – Portugués

- **Consulta:** Como posso entrar em contato com a administração?
- **Resultado esperado:** `resolved`, categoría `institucion`, respuesta en portugués.
- **Resultado obtenido:** se proporcionó correctamente el correo institucional en portugués.
- **Fuentes:** `institucion`.
- **Conclusión:** resultado correcto.

#### Caso 3 – Francés

- **Consulta:** Y aura-t-il des cours en présentiel en janvier 2027?
- **Resultado esperado:** `needs_review`, categoría `calendario`, motivo de derivación en francés.
- **Resultado obtenido:** se explicó en francés la falta de información, manteniendo `answer` en `null`.
- **Fuentes:** `calendario`.
- **Conclusión:** derivación correcta.

#### Caso 4 – Español

- **Consulta:** ¿Programación Inicial tiene costo?
- **Resultado esperado:** `resolved`, categoría `cursos`, sin ejecutar la traducción.
- **Resultado obtenido:** se confirmó que el curso es gratuito sin ejecutar el nodo `Translate Response`.
- **Fuentes:** `cursos`.
- **Conclusión:** resultado correcto.

#### Resultado general

- Estados y categorías correctos: 4/4.
- Contratos JSON válidos: 4/4.
- Idiomas correctos: 4/4.

**Conclusión:** la mejora permitió responder en los cuatro idiomas evaluados, conservando el contrato JSON y los criterios de resolución y derivación. Se publicó la versión v1.2 – Soporte multilingüe del workflow.

### Prueba 13 – Evaluación posterior a la mejora

Se procesaron nuevamente las doce consultas originales utilizando la versión v1.2 del workflow y una configuración independiente, sin modificar el archivo de estado original.

Se preparó un directorio temporal con las doce consultas originales.

```bash
mkdir -p /tmp/gestor-prueba-multilingue/inbox
cp inbox/consulta_0{01..12}.txt /tmp/gestor-prueba-multilingue/inbox/
```

Se creó un archivo `config.json` dentro del directorio temporal con la siguiente configuración:

```json
{
  "webhook_url": "http://127.0.0.1:5678/webhook/consultas",
  "inbox_dir": "inbox",
  "state_file": "state.json"
}
```

Se ejecutó el procesador:

```bash
python3.12 processor.py --config /tmp/gestor-prueba-multilingue/config.json
```

- **Resultado esperado:** conservar los estados, categorías, contenido y cumplimiento del contrato JSON.
- **Resultado inicial:**

```text
Resumen: 9 procesadas, 0 omitidas, 3 con error.
```

Las consultas `consulta_009`, `consulta_010` y `consulta_012` presentaron errores HTTP 500. Al revisar las ejecuciones de n8n, se identificó que Gemini había alcanzado un límite de solicitudes.

Transcurridos unos minutos, se ejecutó nuevamente el procesador.

```text
Resumen: 3 procesadas, 9 omitidas, 0 con error.
```

#### Comparación de resultados

- Consultas con estado `resolved`: 8 antes y 8 después.
- Consultas con estado `needs_review`: 4 antes y 4 después.
- Contratos JSON válidos: 12/12 en ambas evaluaciones.
- Categorías coincidentes: 12/12.
- Errores pendientes: 0.

Las consultas conservaron el contenido esencial de las respuestas originales. Se observaron explicaciones más completas en las consultas 009 y 011, diferencias de redacción y variaciones en la selección de fuentes.

**Conclusión:** se decidió conservar la mejora, dado que permitió responder en diferentes idiomas sin alterar los estados y categorías esperados de las doce consultas originales. También se comprobó la recuperación de consultas ante errores temporales del servicio de Gemini.

## Limitaciones

Durante la integración se presentó un problema de acceso a la documentación institucional desde Docker, que se solucionó recreando el contenedor.

El funcionamiento del sistema depende de la disponibilidad de n8n, Docker, la documentación institucional y el servicio de Gemini.

La incorporación del soporte multilingüe aumentó la cantidad de solicitudes a Gemini, provocando errores temporales que se recuperaron mediante una nueva ejecución del procesador.

El modelo puede presentar variaciones en la redacción de las respuestas y en la selección de fuentes entre diferentes ejecuciones.

La traducción automática puede modificar los nombres originales de los cursos.

El soporte multilingüe se verificó en español, inglés, portugués y francés. No se evaluaron otros idiomas.