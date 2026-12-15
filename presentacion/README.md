# Presentación – Gestor de consultas

**Equipo CodeNexus**

[Acceder a la presentación del proyecto](https://docs.google.com/presentation/d/1xaJVpvw-EEgudZrSuxwOFLJ6BP9Z9iED/edit)

## Instrucciones para la demostración

### Preparación del entorno

- Iniciar Docker y levantar el contenedor de n8n.
- Verificar que el workflow esté publicado.
- Comprobar que las credenciales de Gemini estén configuradas.

Desde la raíz del repositorio, ejecutar:

```bash
docker compose up -d
docker compose ps
```

### 1. Consulta resuelta

Enviar la siguiente consulta al webhook:

```bash
curl -X POST http://localhost:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"demo_001","question":"¿Programación Inicial tiene costo?"}'
```

**Resultado esperado:** estado `resolved`, respuesta indicando que el curso es gratuito y fuente `cursos`.

### 2. Consulta derivada a revisión humana

Enviar la siguiente consulta al webhook:

```bash
curl -X POST http://localhost:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"demo_002","question":"¿Habrá cursos presenciales durante enero de 2027?"}'
```

**Resultado esperado:** estado `needs_review`, justificando la falta de información para responder.

### 3. Fallo técnico y recuperación

- Utilizar una configuración temporal con el puerto incorrecto (5679).
- Ejecutar el procesador y comprobar que se registre el error de conexión.
- Restablecer el puerto correcto (5678).
- Ejecutar nuevamente el procesador.
- Verificar que la consulta se procese correctamente y que los registros anteriores se conserven.

Para reproducir este procedimiento, seguir las pruebas 7 y 8 del [registro de pruebas](../docs/pruebas.md).

## Documentación complementaria

- [Diseño de la solución](../docs/diseno.md)
- [Bitácora del proyecto](../docs/bitacora.md)
- [Registro de pruebas](../docs/pruebas.md)
