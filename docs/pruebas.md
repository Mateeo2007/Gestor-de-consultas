# Registro de pruebas

## Entorno y procedimiento

- Versión del modelo: Gemini 3.5 Flash Lite.
- Versión de n8n: 2.46.5.
- Versión de Python: 3.12.10.
- Fecha: 11/12/2026.
- Comando de ejecución: `python3.12 processor.py`.
- Datos utilizados: doce consultas originales y dos consultas adicionales, `pruebarota.txt` y `pruebavacio.txt`.
- Archivo de configuración: `config.json`.
- Archivo de estado: `data/state.json`.

Se utilizó la URL de producción del webhook:

`http://127.0.0.1:5678/webhook/consultas`

Para repetir las pruebas de persistencia, se debe ejecutar nuevamente el procesador conservando el archivo de estado.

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

## Limitaciones

Durante la integración se presentó un problema de acceso a la documentación institucional desde Docker, que se solucionó recreando el contenedor.

El funcionamiento del sistema depende de la disponibilidad de n8n, Docker, la documentación institucional y el servicio de Gemini.