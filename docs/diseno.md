# Diseño de la solución

## Problema y alcance

El proyecto consiste en desarrollar un sistema que permita gestionar las consultas de los estudiantes del Centro Horizonte, una institución educativa ficticia.

El sistema clasifica las consultas y genera respuestas utilizando exclusivamente la documentación institucional. Cuando la información es insuficiente, la consulta es ambigua o requiere intervención humana, debe derivarse a revisión.

El prototipo funciona de manera local y no realiza gestiones administrativas ni utiliza información externa a la documentación proporcionada.

## Recorrido de una consulta

El sistema integra tres componentes principales:

- **Python:** lee las consultas almacenadas en la carpeta `inbox`, las envía al webhook de n8n, valida las respuestas y guarda los resultados.
- **n8n:** recibe las consultas, lee la base de conocimiento institucional, extrae su contenido y lo incorpora al prompt enviado a Gemini.
- **Gemini:** interpreta y clasifica las consultas, genera respuestas fundamentadas o indica la necesidad de revisión humana.

El recorrido de una consulta es el siguiente:

1. Python lee el archivo de texto e identifica la consulta.
2. Envía el identificador y la pregunta al webhook de n8n.
3. n8n lee y extrae el contenido de la documentación institucional.
4. Gemini recibe la documentación, la consulta y las instrucciones del prompt.
5. n8n devuelve el resultado en formato JSON.
6. Python valida la respuesta y guarda el resultado en `data/state.json`.

## Decisiones

### Estados de las consultas

Se utilizan tres estados:

- `resolved`: consulta respondida con información respaldada por la documentación.
- `needs_review`: consulta que requiere revisión humana.
- `error`: consulta que no pudo procesarse debido a un fallo técnico o a un problema con el archivo de entrada.

### Clasificación y fundamentación

Se utilizan las categorías y los identificadores de fuentes establecidos en la especificación técnica.

El prompt indica que Gemini debe utilizar exclusivamente la documentación institucional, evitar inventar información y devolver una respuesta con los seis campos obligatorios del contrato JSON.

La documentación se incorpora dinámicamente al prompt, evitando tener que modificarlo cada vez que se actualiza la base de conocimiento.

Para adecuar el prompt a la política de respuesta, se actualizaron las reglas 3 y 4 y se incorporaron las reglas 13 a 17, considerando los siguientes criterios:

- Las consultas con varias preguntas solo se resuelven cuando todas pueden responderse con la documentación institucional.
- La ausencia de información no debe interpretarse como una respuesta negativa.
- Las consultas ambiguas, fuera del alcance institucional o que requieren intervención humana se derivan a revisión.
- La categoría se determina según el tema principal de la consulta, independientemente de su estado.

Estas reglas se ajustaron a partir de los resultados obtenidos durante las pruebas. Posteriormente, se verificó su funcionamiento mediante siete casos de prueba y la repetición de las consultas evaluadas anteriormente.

### Comunicación entre componentes

Se utiliza un webhook mediante el método POST para comunicar Python con n8n. El intercambio de información se realiza en formato JSON, lo que permite mantener una estructura definida y validar las respuestas recibidas.

### Persistencia

Los resultados se almacenan en un archivo JSON, utilizando el identificador de cada consulta como clave.

Las consultas finalizadas no se procesan nuevamente, mientras que aquellas con estado `error` pueden volver a intentarse en una ejecución posterior.

### Manejo de errores

El procesador contempla errores de conexión, respuestas inválidas, consultas vacías y archivos de estado corruptos.

Se utiliza un archivo temporal para guardar los resultados y reducir el riesgo de pérdida de información durante la escritura.

## Uso responsable de IA

### Datos

El sistema utiliza documentación institucional ficticia y consultas almacenadas en archivos de texto. La documentación se proporciona a Gemini como contexto para generar las respuestas, sin realizar un entrenamiento del modelo.

La ausencia de información, las consultas ambiguas y los posibles errores de interpretación pueden generar respuestas incorrectas que afecten las decisiones de los estudiantes.

Para reducir este riesgo, se establecieron reglas que indican que las consultas deben responderse exclusivamente con información respaldada por la documentación y derivarse a revisión humana cuando esta sea insuficiente.

### Herramientas y procesos

La solución utiliza Python, n8n, Docker y el modelo Gemini 3.5 Flash Lite.

Durante el desarrollo se ajustaron las reglas del prompt a partir de los resultados obtenidos en las pruebas. También se incorporó soporte multilingüe para favorecer la equidad en el acceso a la información.

Las respuestas se verificaron mediante la validación del contrato JSON y la comparación manual de su contenido con la documentación institucional. Una respuesta con una estructura válida no garantiza que su contenido sea correcto.

Las decisiones tomadas y los resultados obtenidos se encuentran registrados en [bitacora.md](bitacora.md) y [pruebas.md](pruebas.md).

### Seguridad y privacidad

Aunque el prototipo se ejecuta localmente, la documentación institucional, las consultas y las instrucciones del prompt se envían a Gemini para su procesamiento. Los resultados se almacenan localmente.

Cada integrante utiliza sus propias credenciales, configuradas directamente en n8n. Se eliminaron las referencias a las credenciales y los metadatos de la instancia local del workflow exportado. Tampoco se incorporó el archivo de estado al repositorio.

Si el sistema utilizara datos reales, existiría el riesgo de exponer información personal de los estudiantes, por lo que sería necesario incorporar medidas adicionales de protección y anonimización de datos.

### Funcionalidades y limitaciones

El sistema responde consultas institucionales, pero no realiza gestiones administrativas ni sustituye la intervención humana.

El estado `needs_review` y el campo `reason` permiten comunicar de manera transparente cuándo una consulta requiere revisión y por qué.

Las pruebas permitieron identificar limitaciones relacionadas con la variabilidad de las respuestas, los límites de solicitudes a Gemini y la traducción de nombres oficiales. Además, el soporte multilingüe fue evaluado únicamente en español, inglés, portugués y francés.

Estas limitaciones deben comunicarse a los usuarios para evitar que interpreten las respuestas automáticas como decisiones definitivas de la institución.

### Propuestas de mejora

Si bien se implementaron medidas para reducir los riesgos identificados, se plantean las siguientes mejoras pendientes:

- Actualizar periódicamente la documentación institucional.
- Incorporar mecanismos adicionales de verificación del contenido de las respuestas.
- Evaluar otros idiomas y mejorar la precisión de las traducciones.
- Incorporar reintentos automáticos controlados ante fallos temporales del servicio.
- Implementar mecanismos de anonimización y control de acceso antes de utilizar datos reales.

Las medidas implementadas y las mejoras propuestas buscan favorecer la equidad en el acceso a la información, la justicia mediante criterios de resolución consistentes y la transparencia respecto al funcionamiento y las limitaciones del sistema.
