# Sistema Inteligente de Gestión de Consultas

Se comenzó a escribir esta bitácora el 1ero de diciembre de 2026 con el objetivo de dejar por escrito el procedimiento que hemos atravesado para culminar el proyecto final llamado “Sistema Inteligente de Gestión de Consultas”,perteneciente a la UTEC. El mismo se presentará el día 15 de diciembre de 2026.

El equipo fue llamado “Codenexus” y se integra por Mateo Camejo, Sofia Feo y Estefanie Marquisio.

**Fecha:** 1/12/2026

**Responsable de la redacción:** Mateo Camejo

**Hora:** 16:05

**Motivo de la entrada:**

El propósito de esta actividad fue crear y establecer una plantilla estandarizada para las bitácoras del proyecto, con el objetivo de utilizarla como referencia en futuras entradas. De esta manera, se busca mantener un registro organizado, claro y uniforme de las actividades realizadas, las decisiones tomadas y los avances alcanzados durante el desarrollo del proyecto.

**Uso de inteligencia artificial:**

No se utilizó inteligencia artificial para redactar el contenido de esta entrada. Sin embargo, durante el proceso de diseño y elaboración de la plantilla de la bitácora se utilizó la herramienta de inteligencia artificial integrada en Trello como apoyo.

**Acciones realizadas en el proyecto:**

No se realizaron acciones directamente relacionadas con el desarrollo o la implementación del proyecto durante esta instancia. La actividad estuvo exclusivamente orientada a la organización y estructuración del formato que se utilizará para documentar el trabajo futuro.

---

**Fecha:** 1/12/2026

**Responsable de la redacción:** Mateo Camejo

**Hora:** 16:10

**Motivo de la entrada:**

Esta instancia marcó el comienzo formal del proyecto. Durante la jornada se mantuvo una conversación con el profesor para conocer y aclarar las pautas generales del trabajo, así como los requisitos y criterios que se tendrán en cuenta para su posterior defensa.

Además, los integrantes del grupo realizaron una primera instancia de organización y planificación del trabajo. Se definió la modalidad de trabajo que se seguirá durante el desarrollo del proyecto, se coordinaron los horarios disponibles de cada integrante y se establecieron los principales canales de comunicación. En este sentido, se acordó utilizar Discord como medio de comunicación para facilitar el intercambio de información, la coordinación de tareas y el seguimiento de los avances.

**Uso de inteligencia artificial:**

No se utilizó inteligencia artificial durante esta instancia.

**Acciones realizadas en el proyecto:**

Como primera acción técnica, se creó el repositorio denominado «Gestor de Consultas» en GitHub, que funcionará como espacio central de trabajo para el desarrollo del proyecto y donde se almacenarán los archivos, documentos y futuras implementaciones.

Dentro del repositorio se comenzó con la configuración y organización inicial de la estructura del proyecto. Entre las primeras acciones realizadas se encuentra la creación del archivo README.md, que servirá para documentar y presentar información relevante sobre el proyecto, sus objetivos y las instrucciones necesarias para su utilización.

---

**Fecha:** 2/12/2026

**Responsable de la redacción:** Mateo Camejo

**Hora:** 01:59

**Motivo de la entrada:**

El objetivo de esta instancia fue preparar y configurar el entorno de trabajo necesario para comenzar con el desarrollo del proyecto lo antes posible. Se buscó disponer de las herramientas y los programas requeridos para poder llevar adelante las distintas tareas técnicas, evitando posibles inconvenientes durante las siguientes etapas de implementación.

**Uso de inteligencia artificial:**

Sí, se utilizó inteligencia artificial como herramienta de apoyo para investigar y comprender los errores que surgieron durante el proceso de instalación de Docker. Su utilización permitió buscar posibles causas de los inconvenientes y encontrar alternativas para solucionarlos.

**Acciones realizadas en el proyecto:**

No se realizaron modificaciones directamente relacionadas con el código o la implementación del proyecto. Sin embargo, se avanzó en la preparación del entorno de desarrollo, instalando y configurando las herramientas necesarias para trabajar.

**Descripción detallada del proceso:**

Debido a que el equipo utilizado no cuenta con una instalación convencional de Windows 10, no fue posible realizar la instalación de Docker de manera directa. Por este motivo, fue necesario buscar una alternativa que permitiera disponer de dicha herramienta y utilizarla correctamente.

Como solución, se procedió a instalar VirtualBox, dentro del cual se configuró una máquina virtual con el sistema operativo Linux Mint. Una vez preparado este entorno, se comenzó con la instalación de Docker. Durante el procedimiento surgieron diversos errores que requirieron investigar sus causas y probar diferentes soluciones.

Para resolver estos inconvenientes, se consultaron distintas fuentes de información, entre ellas publicaciones y respuestas de Stack Overflow, donde se encontraron comandos que permitieron solucionar varios de los problemas presentados. Este proceso llevó un tiempo considerable debido a las dificultades de configuración, pero finalmente se logró completar la instalación de Docker satisfactoriamente.

Por otra parte, se comprobó que Python ya se encontraba instalado en el entorno y que n8n en su versión local también estaba funcionando correctamente.

**Resultado obtenido:**

Al finalizar esta instancia, se logró disponer de un entorno de trabajo preparado para continuar con el proyecto. Docker quedó instalado y listo para utilizarse, Python se encontraba disponible y n8n local estaba funcionando. De esta manera, se completó una parte importante de la preparación técnica necesaria para comenzar con las tareas de desarrollo.

---

## TAREA 1

**Fecha:** 3/12/2026

**Responsable de la redacción:** Sofía Feo

**Hora:** 14:31

**Motivo de la entrada:**

El objetivo de esta instancia fue realizar la instalación y configuración de las herramientas tecnológicas necesarias para preparar el entorno de desarrollo del proyecto. Se buscó comprobar que cada una de ellas estuviera correctamente instalada y funcionando, de manera que el equipo pudiera comenzar a trabajar en las siguientes etapas de implementación.

**Uso de inteligencia artificial:**

Sí, se utilizó inteligencia artificial como herramienta de apoyo durante el proceso de instalación y configuración de los programas. Su utilización fue necesaria debido a los inconvenientes que se presentaron al trabajar desde la Terminal, ya que algunas descargas no se completaban correctamente y, en determinadas ocasiones, la Terminal se reiniciaba. Mediante la IA se buscaron posibles soluciones y orientaciones para poder descargar, instalar y activar las herramientas requeridas.

**Acciones realizadas en el proyecto:**

Durante esta instancia se instalaron, configuraron y verificaron las siguientes herramientas:
- Python: se realizó la instalación y se comprobó que estuviera disponible la versión requerida para el proyecto (3.11 o superior).
- Docker: se llevó a cabo la instalación y posteriormente se verificó su correcto funcionamiento. La versión instalada y comprobada fue la 29.10.1.
- Docker Compose: se verificó su instalación y funcionamiento, comprobando que se encontrara disponible la versión 5.8.1.
- n8n: se inició el servicio de manera local utilizando el archivo compose.yaml proporcionado por el starter del proyecto.

**Problemas encontrados:**

Durante el proceso de preparación del entorno de trabajo surgieron algunas dificultades técnicas que retrasaron la instalación de las herramientas. En primer lugar, Docker no se encontraba disponible desde la Terminal, lo que impedía continuar directamente con determinados procedimientos de configuración.

Además, la descarga de los programas y sus respectivos componentes llevó bastante tiempo. Se presentaron inconvenientes con la Terminal, ya que algunas descargas no se iniciaban o no se completaban correctamente y, en ocasiones, la aplicación se reiniciaba inesperadamente.

**Soluciones implementadas:**

Para superar los inconvenientes, se realizaron diferentes intentos de instalación y configuración, trabajando con paciencia hasta conseguir que las herramientas estuvieran disponibles. Se utilizó inteligencia artificial para obtener orientación sobre los comandos necesarios, identificar posibles causas de los errores y encontrar alternativas para completar las instalaciones.

A pesar de las dificultades presentadas durante el proceso, se logró avanzar hasta conseguir instalar y activar las herramientas necesarias para el desarrollo.

**Resultado obtenido:**

Se completó satisfactoriamente la preparación inicial del entorno de trabajo. Python, Docker y Docker Compose quedaron instalados y verificados, mientras que n8n pudo iniciarse localmente mediante el archivo de configuración proporcionado por el starter. Esto permitió contar con las herramientas fundamentales para continuar con el desarrollo del proyecto Gestor de Consultas.

---

## TAREA 2 PARTE 1

**Responsable de la redacción:** Sofía Feo

**Fecha de realización:** Del 3 al 5 de diciembre de 2026.

### 1. Preparación del entorno de trabajo

Durante estas jornadas comencé preparando mi MacBook para poder trabajar en el desarrollo del proyecto. Para ello, instalé y configuré las herramientas necesarias, principalmente Python y Docker.

Python fue utilizado como lenguaje de programación para desarrollar y ejecutar el procesador principal del proyecto. Por otro lado, Docker permitió preparar el entorno necesario para trabajar con n8n de manera local.

Para ejecutar el programa desde la Terminal utilicé el siguiente comando:

````
python3 processor.py
````

### 2. Descarga y análisis del repositorio

En primer lugar, ingresé al repositorio de GitHub creado previamente por Mateo Camejo, denominado «Gestor de Consultas», y descargué una copia del proyecto para poder trabajar localmente desde mi computadora.

Una vez descargado, realicé una primera revisión de su estructura con el objetivo de comprender cómo estaban organizados los archivos y cuál era la función de cada uno.

Entre los principales elementos identificados se encontraban:
- processor.py: archivo principal encargado de ejecutar el procesamiento de las consultas.
- http_client.py: módulo responsable de establecer la comunicación HTTP con n8n.
- config.example.json: archivo de referencia para configurar los parámetros necesarios.
- Archivos de consultas: contenían las preguntas que debían procesarse.
- Documentación institucional: proporcionaba la información necesaria para responder las consultas.
- Workflow de n8n: contenía el flujo de trabajo encargado de gestionar las solicitudes y comunicarse con el modelo de inteligencia artificial.
- Archivos de pruebas: utilizados para comprobar el funcionamiento de los distintos componentes.

Comencé analizando especialmente el archivo processor.py, ya que constituía el punto de entrada principal del programa. Revisé las operaciones que debía realizar: leer los archivos de consultas, obtener sus identificadores, extraer las preguntas, enviar la información a n8n, recibir las respuestas y validar que los resultados cumplieran con el formato establecido.

Posteriormente, revisé http_client.py, con el propósito de comprender cómo se realizaba la comunicación entre Python y el servicio de n8n.

También preparé el archivo config.json, utilizando como referencia config.example.json, para disponer de los parámetros de configuración necesarios para la ejecución local.

### 3. Configuración de n8n y revisión del workflow

Una vez preparado el entorno de trabajo, utilicé Docker para configurar una instancia local de n8n.

Ingresé a n8n desde el navegador e importé el workflow correspondiente al proyecto. A continuación, comencé a revisar los nodos que lo componían para comprender el recorrido de los datos y la función de cada elemento.

Los principales nodos identificados fueron:
- Webhook: recibía las consultas enviadas desde Python.
- Basic LLM Chain: gestionaba el envío de información al modelo de inteligencia artificial.
- Read/Write Files from Disk: permitía trabajar con los archivos necesarios para el procesamiento.
- Respond to Webhook: devolvía la respuesta generada a Python.

Realicé una revisión de las conexiones entre los diferentes nodos para comprender cómo se transmitía la información desde que ingresaba una consulta hasta que se generaba y devolvía una respuesta.

Además, configuré la conexión con Gemini mediante su API. El modelo indicado para el proyecto era:

gemini-3.5-flash-lite

Posteriormente, revisé la configuración del nodo Basic LLM Chain para comprobar que Gemini recibiera tanto la documentación institucional como la consulta correspondiente. El objetivo era que el modelo pudiera utilizar la información proporcionada para elaborar respuestas adecuadas.

### 4. Comunicación entre Python y n8n

Una vez revisado el funcionamiento general del workflow, analicé cómo debía realizarse el intercambio de información entre Python y n8n.

La estructura utilizada como referencia para enviar cada consulta fue la siguiente:

````
payload = {
    "id": consultation_id,
    "question": question
}
````

En esta estructura, el campo id identificaba de manera única cada consulta, mientras que question contenía el texto de la pregunta que debía procesarse.

Uno de los aspectos importantes de esta comunicación era conservar el identificador original durante todo el procedimiento. Esto permitiría relacionar correctamente cada respuesta con la consulta que la había generado y evitar confusiones entre los diferentes registros.

### 5. Validación de la estructura JSON

También revisé el formato que debía devolver n8n una vez finalizado el procesamiento de cada consulta.

La estructura JSON establecida como referencia era la siguiente:

````
{
    "id": "consulta_001",
    "category": "categoria",
    "status": "estado",
    "answer": "respuesta",
    "reason": "motivo",
    "sources": []
}
````

Analicé la función de cada uno de los campos y comprobé que Python debía validar la estructura recibida antes de aceptar una respuesta.

Entre los aspectos que debían comprobarse se encontraban:
- Que la respuesta tuviera un formato JSON válido.
- Que estuvieran presentes los campos obligatorios.
- Que el identificador recibido coincidiera con el identificador enviado originalmente.
- Que los valores de los campos respetaran las condiciones y los valores permitidos por el contrato establecido.
- Que la información devuelta pudiera procesarse correctamente desde Python.

Esta validación era fundamental para garantizar la consistencia de los resultados y evitar que se aceptaran respuestas incompletas o asociadas a consultas incorrectas.

### 6. Primeras pruebas de ejecución y errores encontrados

Después de revisar los archivos y las configuraciones, ejecuté el programa desde la Terminal utilizando nuevamente:

````
python3 processor.py
````

Durante la ejecución apareció el siguiente error:

**Webhook 404 error**

Este mensaje indicaba que no se encontraba el Webhook solicitado por Python.

Para investigar el problema, consulté a la inteligencia artificial y analicé las posibles causas del error. Como siguiente paso, decidí comprobar la conexión directamente desde la Terminal, sin utilizar el procesador principal de Python.

Para ello, utilicé curl, una herramienta que permite enviar solicitudes HTTP y comprobar la comunicación con un servicio.

La primera prueba se realizó mediante el siguiente comando:

````
curl -i -X POST "<TU_WEBHOOK_URL>" \
-H "Content-Type: application/json" \
-d '{"id": "prueba_001", "question": "¿Cuánto dura el curso?"}'
````

Esta prueba permitió identificar que era necesario revisar la activación y publicación del workflow para utilizar correctamente el endpoint de producción.

Volví a ingresar a n8n y realicé las comprobaciones correspondientes.

Al continuar con las pruebas, apareció otro mensaje que indicaba que el Webhook esperaba recibir una solicitud de tipo POST, pero estaba recibiendo una solicitud GET.

Para corregir esta situación, volví a realizar la prueba utilizando explícitamente el método POST y la dirección local del Webhook:

````
curl -i -X POST "http://localhost:5678/webhook/consultas" \
-H "Content-Type: application/json" \
-d '{"id": "prueba_001", "question": "¿Cuánto dura el curso?"}'
````

Después de revisar la configuración y realizar nuevas pruebas, conseguí obtener la siguiente respuesta:

**HTTP 200 OK**

Este resultado confirmó que el Webhook estaba respondiendo correctamente a la solicitud enviada mediante curl.

Sin embargo, todavía era necesario comprobar que el procesamiento completo funcionara correctamente desde Python.

### 7. Detección de errores en los identificadores

Una vez comprobada la respuesta del Webhook, volví a ejecutar el procesador principal:

````
python3 processor.py
````

El resultado mostró que una consulta se había procesado correctamente, mientras que otras doce consultas presentaban errores.

Al revisar los mensajes devueltos, identifiqué diferentes inconvenientes relacionados con los identificadores de las consultas.

En algunos casos, el identificador recibido estaba vacío. Por ejemplo:

````
El identificador recibido ('') no coincide
con el enviado ('consulta_002')
````

El mismo inconveniente apareció también con consulta_003.

En otras situaciones, los identificadores recibidos no correspondían con los enviados originalmente. Por ejemplo:

````
El identificador recibido ('CONSULTA-001')
no coincide con el enviado ('consulta_013')
````

También se detectó que, para consulta_008, el sistema recibía consulta_001 en lugar del identificador esperado.

Estos resultados indicaban que los identificadores podían estar perdiéndose, modificándose o asociándose incorrectamente durante el procesamiento de las consultas.

Por este motivo, continué investigando el recorrido de la información dentro del workflow para identificar en qué etapa podía estar produciéndose el inconveniente.

### 8. Problemas detectados en el envío de información a Gemini

Durante la revisión del workflow encontré otro inconveniente importante.

Al analizar el prompt utilizado por el modelo de inteligencia artificial, observé que los siguientes apartados aparecían vacíos:

````
DOCUMENTACIÓN:
CONSULTA:
````

Esto indicaba que Gemini no estaba recibiendo correctamente la documentación institucional ni la pregunta que debía responder.

La ausencia de estos datos podía afectar directamente la generación de respuestas, ya que el modelo no contaba con la información necesaria para procesar adecuadamente cada consulta.

A partir de este hallazgo, analicé nuevamente el recorrido de los datos entre los nodos del workflow para intentar identificar dónde se estaba interrumpiendo o modificando la transmisión de información.

### 9. Uso de inteligencia artificial durante el desarrollo

Durante las diferentes etapas de trabajo utilicé herramientas de inteligencia artificial como apoyo para comprender las instrucciones del proyecto, analizar los archivos de Python, preparar comandos para la Terminal, interpretar los mensajes de error y revisar el funcionamiento de n8n.

También utilicé Gemini como modelo de inteligencia artificial dentro del propio workflow, de acuerdo con la arquitectura planteada para el proyecto.

La inteligencia artificial fue una herramienta de asistencia durante la resolución de problemas, pero las configuraciones, ejecuciones y comprobaciones se realizaron posteriormente para analizar los resultados obtenidos y determinar qué aspectos funcionaban correctamente y cuáles necesitaban modificaciones.

### 10. Compartir los avances con el equipo

Después de realizar las configuraciones y diferentes pruebas, decidí compartir los avances con mis compañeros a través de GitHub.

Subí el workflow de n8n al repositorio del proyecto para que los demás integrantes pudieran acceder a él, revisar su configuración y continuar investigando los inconvenientes encontrados.

Consideré importante compartir el trabajo en esta instancia porque todavía existían errores en el procesamiento de las consultas y era necesario continuar trabajando en equipo para identificar sus causas y encontrar una solución.

De esta manera, los demás integrantes pudieron disponer de los archivos y las configuraciones que había utilizado durante las pruebas, facilitando la continuidad del desarrollo.

### 11. Resultado obtenido y estado del proyecto

Al finalizar las jornadas de trabajo, se habían logrado avances importantes en la preparación del entorno, la revisión de la estructura del repositorio y la configuración de la comunicación entre Python y n8n.

Se consiguió comprobar que el Webhook respondía correctamente a las solicitudes enviadas mediante curl, obteniendo una respuesta HTTP 200 OK. Sin embargo, al ejecutar el procesador principal desde Python, todavía se presentaban errores en la integración y en la correspondencia de los identificadores de las consultas.

Asimismo, se detectó que la documentación institucional y las preguntas no estaban llegando correctamente al prompt de Gemini, lo que impedía garantizar el procesamiento adecuado de todas las consultas.

Por lo tanto, al finalizar esta instancia, el proyecto todavía no funcionaba completamente. Si bien se habían conseguido avances en la configuración y se habían identificado algunos de los problemas principales, quedaban pendientes nuevas revisiones y pruebas para corregir los errores de comunicación y transmisión de datos.

Finalmente, compartí los avances mediante GitHub para que pudiéramos continuar investigando y trabajando en conjunto con el resto del equipo.

---

## TAREA 2 PARTE 2

**Responsable de la redacción:** Mateo Camejo

**Fecha:** 6/12/2026

**Hora:** 05:19

### 1. Motivo de la entrada

El objetivo de esta instancia fue revisar el desarrollo de la Tarea 2 del proyecto «Gestor de Consultas», comprobar el funcionamiento de los diferentes componentes y corregir los errores que se habían presentado durante las ejecuciones anteriores.

El trabajo se centró principalmente en revisar la configuración de n8n, la comunicación entre Python y el Webhook, la lectura de los archivos de consulta, el acceso a la base de conocimiento y la validación de las respuestas generadas por el modelo de inteligencia artificial.

Además, se buscó verificar que el comportamiento del workflow fuera coherente con las condiciones establecidas en el código de processor.py y con los requisitos de la documentación del proyecto.

### 2. Uso de inteligencia artificial

Sí, se utilizó inteligencia artificial como herramienta de apoyo para comprender el código, investigar los errores encontrados y realizar las modificaciones necesarias en la configuración del proyecto.

Es importante aclarar que la IA no se utilizó únicamente para obtener soluciones directas. Cada respuesta proporcionada fue seguida de nuevas preguntas para comprender el motivo de cada modificación, resolver dudas específicas y comprobar si las indicaciones recibidas estaban respaldadas por la documentación de referencia.

Se adjuntó una imagen como ejemplo de uno de los distintos prompts utilizados durante este proceso. La información proporcionada por la IA fue contrastada con la documentación correspondiente, verificando que las modificaciones realizadas fueran coherentes con los requisitos del proyecto.

### 3. Configuración inicial de los archivos y herramientas

Como primera acción, se creó el archivo config.json, necesario para que el archivo principal processor.py pudiera disponer de los parámetros de configuración requeridos.

Para elaborarlo, se utilizó como referencia el archivo config.example.json, realizando una copia de su estructura y preparando la configuración local correspondiente.

Posteriormente, se importó en la instancia local de n8n el workflow que se encontraba dentro de la carpeta del proyecto.

También se configuró la conexión con la API de Gemini, utilizando el modelo indicado para el desarrollo. Se tuvo especial cuidado de no guardar la clave de la API en el repositorio de GitHub, con el objetivo de evitar exponer credenciales privadas.

### 4. Resolución del error «Webhook 404 error»

Uno de los primeros inconvenientes que se buscó solucionar fue el error Webhook 404 error, que aparecía al ejecutar el archivo processor.py mediante Python 3.

Para investigar el origen del problema, utilicé inteligencia artificial como apoyo. La primera recomendación fue comprobar directamente la dirección del Webhook mediante una solicitud HTTP, para determinar si el error estaba relacionado con la URL o con la configuración del workflow.

Para realizar esta comprobación se utilizó el siguiente comando:

````
curl -i -X POST "<TU_WEBHOOK_URL>" \
-H "Content-Type: application/json" \
-d '{"id": "prueba_001", "question": "¿Cuánto dura el curso?"}'
````

Al ejecutar el comando, n8n mostró un mensaje en la Terminal indicando que era necesario activar y publicar previamente el workflow. Este paso había quedado pendiente, por lo que procedí a realizarlo.

Después de publicar el workflow y repetir la prueba, apareció un nuevo error que indicaba que el Webhook esperaba recibir una solicitud de tipo POST, pero estaba recibiendo una solicitud GET.

Para corregirlo, utilicé explícitamente el método POST mediante el siguiente comando:

````
curl -X POST "http://127.0.0.1:5678/webhook/consultas" \
-H "Content-Type: application/json" \
-d '{"id": "prueba_001", "question": "¿Cuánto dura el curso?"}'
````

De esta manera, pude comprobar la comunicación con el Webhook utilizando el método HTTP esperado.

### 5. Revisión de las ejecuciones de n8n y corrección de la lectura de archivos

Una vez solucionado el inconveniente inicial, continué investigando los errores que aparecían durante el procesamiento.

Para ello, ingresé a la pestaña Executions de n8n, donde se pueden consultar los resultados de las ejecuciones de cada workflow y observar qué nodos presentan errores.

Durante esta revisión encontré que el nodo Read/Write Files from Disk estaba fallando porque no conseguía localizar el archivo que esperaba recibir.

Para solucionar este problema, decidí recrear el contenedor de Docker utilizando el siguiente comando:

````
docker compose up -d --force-recreate
````

Esta acción permitió renovar el contenedor y continuar con las pruebas del workflow.

Sin embargo, al volver a ejecutar processor.py, apareció otro inconveniente relacionado con los identificadores de las consultas.

Al analizar los archivos de la carpeta /inbox, observé que el procesamiento estaba utilizando repetidamente el identificador consulta_001, independientemente del archivo que estuviera leyendo.

Esto provocaba errores de validación, ya que el identificador recibido por Python no coincidía con el identificador correspondiente a la consulta original.

### 6. Modificaciones realizadas en el prompt de Basic LLM Chain

A partir del problema detectado con los identificadores, decidí revisar el nodo Basic LLM Chain.

Al observar los resultados de sus ejecuciones, comprobé que el identificador no estaba cambiando dinámicamente de acuerdo con el archivo y la consulta que se estaban procesando.

Por este motivo, realicé modificaciones en el prompt para mejorar la transmisión de los datos y asegurar que Gemini recibiera la información correspondiente a cada solicitud.

Las modificaciones incorporadas fueron las siguientes:

**a. Incorporación de la documentación**

En el apartado DOCUMENTACIÓN se añadió:

````
{{ Buffer.from($json.data.data, 'base64').toString('utf8') }}
````

El objetivo de esta expresión era convertir el contenido recibido en formato Base64 a texto legible para que pudiera utilizarse dentro del prompt.

**b. Incorporación dinámica de los datos de la consulta**

En el apartado CONSULTA se añadieron las siguientes expresiones:

````
id: {{ $('Webhook').item.json.body.id }}
question: {{ $('Webhook').item.json.body.question }}
````

De esta manera, el prompt podía recuperar directamente desde el Webhook el identificador y la pregunta correspondientes a la solicitud recibida.

**c. Modificación de las reglas de clasificación**

En la regla 5 se incorporó la siguiente aclaración:

````
(solo valores permitidos: institucion, cursos, inscripciones,
calendario, certificaciones; sin duplicados)
````

Esta modificación buscaba limitar los valores posibles de la clasificación y evitar categorías no contempladas en el contrato establecido.

**d. Formato de respuesta**

En la regla 6 se añadió:

````
sin bloques markdown (sin ```json)
````

El objetivo era evitar que Gemini devolviera el JSON dentro de bloques de código Markdown, ya que el procesador necesitaba recibir una estructura JSON que pudiera validar directamente.

**e. Corrección del campo reason**

En la regla 9 se incorporó:

````
reason debe ser null y sources debe incluir al menos una fuente.
````

Esta modificación fue especialmente importante porque se detectó una diferencia entre las instrucciones del prompt y las validaciones implementadas en Python.

**f. Conservación del identificador en la respuesta**

En la regla 11 se añadió:

````
({{ $('Webhook').item.json.body.id }})
````

Con esto se buscó reforzar la correspondencia entre el identificador recibido originalmente y el que debía aparecer en la respuesta generada.

### 7. Corrección de una inconsistencia entre el prompt y processor.py

Durante la revisión también se identificó una diferencia importante entre las instrucciones proporcionadas al modelo y las condiciones exigidas por el código Python.

En el prompt original se indicaba:

«Si status es resolved, answer debe contener la respuesta y reason debe explicar brevemente el resultado».

Sin embargo, el archivo processor.py establecía una condición diferente:

````
"Una respuesta 'resolved' debe tener 'reason': null."
````

Esto significaba que, cuando el estado de una consulta era resolved, Python esperaba que el campo reason tuviera el valor null y no una explicación escrita en texto.

Por lo tanto, si Gemini generaba una respuesta con contenido textual dentro de reason, el procesador rechazaba el resultado porque no cumplía con el contrato definido en el código.

Para resolver esta inconsistencia, se modificó el prompt de Basic LLM Chain, incorporando la indicación de que reason debía ser null y que sources debía incluir al menos una fuente.

De esta manera, se buscó mantener la coherencia entre las instrucciones que recibía el modelo y las validaciones que posteriormente realizaba Python.

### 8. Problema con la lectura de knowledge_base.md

Una vez corregidos los inconvenientes anteriores, apareció otro problema durante las pruebas.

Aunque el sistema conseguía leer los archivos .txt ubicados en la carpeta /inbox, el nodo Basic LLM Chain no estaba recibiendo correctamente el contenido del archivo knowledge_base.md.

Como consecuencia, al ejecutar processor.py, todas las consultas terminaban clasificadas como needs_review, independientemente de que las respuestas estuvieran disponibles o no dentro de la base de conocimiento.

Esto indicaba que el modelo no estaba disponiendo de la documentación institucional necesaria para evaluar y responder las preguntas.

Para solucionar este inconveniente, decidí modificar la estructura del workflow.

Se incorporó un nuevo nodo denominado Extract From Text File, ubicado entre los nodos Read/Write Files from Disk y Basic LLM Chain.

La finalidad de este nuevo nodo era extraer el contenido textual del archivo de conocimiento y facilitar su transmisión al modelo de inteligencia artificial.

Además, se eliminó del prompt el contenido que anteriormente aparecía debajo del apartado DOCUMENTACIÓN, reemplazándolo por la siguiente expresión:

````
{{ $json.data }}
````

Con esta modificación, Basic LLM Chain podía recibir el texto extraído por el nuevo nodo y utilizarlo como documentación de referencia para procesar las consultas.

### 9. Problema con el archivo state.json

Después de realizar las modificaciones en el workflow y ejecutar nuevamente las consultas, observé que seguían apareciendo los mismos resultados: todas las consultas continuaban clasificándose como needs_review.

Inicialmente, esto parecía indicar que las modificaciones realizadas no habían solucionado el problema de lectura de la base de conocimiento.

Sin embargo, después de investigar el comportamiento del sistema, identifiqué que el inconveniente estaba relacionado con el archivo state.json.

Este archivo almacenaba el estado de las consultas procesadas anteriormente. Como se había generado durante las primeras ejecuciones, contenía información correspondiente al prompt anterior, que todavía presentaba errores en el procesamiento.

Por este motivo, aunque el workflow ya había sido corregido, el sistema continuaba utilizando el estado previamente almacenado.

Para solucionar la situación, eliminé el archivo state.json, permitiendo que las consultas pudieran procesarse nuevamente con las modificaciones incorporadas.

Esta instancia permitió comprender la importancia de tener en cuenta los archivos de estado y la persistencia de información entre distintas ejecuciones del programa.

### 10. Pruebas adicionales

Una vez realizadas las correcciones, continué comprobando el comportamiento del sistema mediante pruebas con diferentes tipos de archivos.

En particular, incorporé dos casos de prueba en la carpeta /inbox:
- Un archivo vacío.
- Un archivo dañado o con contenido incorrecto.

Ambas pruebas se ejecutaron correctamente, lo que permitió comprobar que el sistema respondía adecuadamente ante estos casos y que no se producían inconvenientes durante su procesamiento.

Estas comprobaciones fueron importantes para verificar el comportamiento del programa frente a entradas que no contenían información válida o que presentaban problemas de contenido.

### 11. Actualización del repositorio y comunicación con el equipo

Después de realizar las modificaciones y las pruebas correspondientes, subí los avances al repositorio de GitHub para mantener actualizado el trabajo y permitir que los demás integrantes pudieran acceder a los cambios realizados.

También comuniqué al equipo las modificaciones implementadas y los resultados obtenidos, de manera que todos pudieran conocer el estado actual del proyecto.

Al finalizar esta instancia, consideré que uno de los aspectos que todavía quedaban pendientes era completar las instrucciones de ejecución dentro del archivo README.md, para facilitar la instalación, configuración y utilización del proyecto por parte de cualquier integrante o persona que necesitara ejecutarlo.

### 12. Resultado obtenido y estado del proyecto

Durante esta jornada se consiguieron resolver varios de los problemas que impedían el funcionamiento adecuado de la Tarea 2.

Entre los principales avances se destacan:
- Creación y configuración del archivo config.json.
- Importación y configuración del workflow de n8n.
- Configuración de la API de Gemini, sin incorporar las credenciales privadas al repositorio de GitHub.
- Resolución del error inicial Webhook 404 error.
- Corrección de la lectura de archivos mediante la recreación del contenedor de Docker.
- Modificación del prompt de Basic LLM Chain para recuperar dinámicamente los identificadores y las preguntas.
- Corrección de inconsistencias entre el contrato de respuesta y las validaciones de processor.py.
- Incorporación del nodo Extract From Text File para facilitar la lectura de knowledge_base.md.
- Corrección del problema relacionado con la información almacenada en state.json.
- Realización satisfactoria de pruebas con archivos vacíos y dañados.
- Actualización del repositorio de GitHub y comunicación de los avances al equipo.

En conclusión, se logró avanzar considerablemente en la revisión y corrección de la Tarea 2, solucionando distintos errores relacionados con la comunicación entre Python y n8n, la transmisión de información a Gemini y la lectura de la base de conocimiento.

Como siguiente paso, quedaría completar y verificar las instrucciones de ejecución en README.md, además de continuar con las comprobaciones finales del proyecto para asegurar que todos sus componentes funcionen de acuerdo con los requisitos establecidos.

---

<img width="739" height="390" alt="bitacora-evidencia" src="https://github.com/user-attachments/assets/52b46e06-4e3e-45de-9bc0-f85b419468b4" />


## TAREA 3 PARTE 1

**Responsable de la redacción:** Estefanie Marquisio

**Fecha:** 7/12/2026

**Hora:** 19:44

### 1. Motivo de la entrada

El objetivo de esta instancia fue desarrollar la Tarea 3 del proyecto «Gestor de Consultas», centrada en la configuración, implementación y documentación del workflow de consultas mediante n8n.

Durante esta jornada se trabajó en la importación y configuración del flujo de trabajo, la conexión con el modelo de inteligencia artificial Gemini, la comprobación de la comunicación mediante el Webhook y la verificación de que las respuestas generadas cumplieran con el contrato JSON establecido en la especificación técnica.

Además, se realizaron las modificaciones necesarias para preparar los archivos que debían incorporarse al repositorio de GitHub, incluyendo el workflow y la documentación correspondiente al diseño de la solución.

### 2. Uso de inteligencia artificial

Principalmente, se recurrió a ella para resolver dudas relacionadas con el funcionamiento y la configuración de n8n, investigar las dificultades que surgieron durante la ejecución del Webhook y comprobar si las modificaciones realizadas cumplían con los requisitos establecidos en la consigna.

La IA permitió obtener orientación sobre los procedimientos de configuración y posibles soluciones a los errores encontrados. Las indicaciones recibidas fueron utilizadas como referencia para continuar con las pruebas y verificar el funcionamiento de los distintos componentes.

### 3. Importación y revisión del workflow en n8n

Como primera actividad, importé el workflow del proyecto en mi entorno local de n8n. Una vez importado, comencé a revisar la configuración y el funcionamiento de los nodos que componían el flujo de trabajo.

Los nodos identificados fueron:
- Webhook: encargado de recibir las consultas enviadas desde el exterior, en este caso desde Python.
- Read/Write Files from Disk: utilizado para acceder a los archivos necesarios para el procesamiento.
- Extract from File: encargado de extraer el contenido de los archivos para que pudiera utilizarse posteriormente.
- Basic LLM Chain: responsable de organizar la información y enviarla al modelo de inteligencia artificial.
- Google Gemini Chat Model: encargado de generar
- Respond to Webhook: utilizado para devolver el resultado del procesamiento a quien realizó la solicitud.

Durante esta revisión apareció una advertencia en el nodo correspondiente a Gemini. El inconveniente se debía a que las credenciales necesarias para utilizar el servicio no estaban configuradas en mi entorno local.

Para solucionar esta situación, generé una clave API mediante Google AI Studio y posteriormente la configuré en n8n, utilizando el modelo Gemini 3.5 Flash Lite.

De esta manera, quedó establecida la conexión necesaria para que el workflow pudiera comunicarse con el modelo de inteligencia artificial.

### 4. Comprobación del acceso a la documentación institucional

Una vez configurada la conexión con Gemini, procedí a comprobar que el archivo de conocimiento institucional estuviera correctamente disponible dentro del contenedor de Docker.

Para realizar esta verificación utilicé el siguiente comando desde la Terminal:

````bash
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
````

Este comando permitió comprobar la disponibilidad del archivo knowledge_base.md dentro de la ruta correspondiente al contenedor de n8n.

La comprobación era importante porque el modelo debía disponer de la documentación institucional para poder responder las consultas utilizando información de referencia y no generar respuestas sin fundamento documental.

### 5. Revisión y configuración del prompt de Basic LLM Chain

Posteriormente, revisé el prompt configurado en el nodo Basic LLM Chain para comprobar que los datos necesarios se incorporaran dinámicamente durante el procesamiento de cada consulta.

Se verificó la presencia de las siguientes expresiones:

**Contenido de la documentación institucional:**

````javascript
{{ $json.data }}
````

Esta expresión permitía incorporar el contenido extraído de la documentación institucional para que Gemini pudiera utilizarlo como fuente de información.

**Identificador de la consulta:**

````javascript
{{ $('Webhook').item.json.body.id }}
````

Esta expresión recuperaba el identificador recibido por el Webhook, permitiendo conservar la correspondencia entre la consulta original y la respuesta generada.

**Pregunta recibida:**

````javascript
{{ $('Webhook').item.json.body.question }}
````

Esta expresión permitía incorporar al prompt la pregunta enviada por el usuario.

Además de estas expresiones, revisé las instrucciones relacionadas con las categorías, los estados posibles, las fuentes de información y los campos obligatorios que debía contener la respuesta JSON.

El objetivo de esta revisión era asegurar que Gemini recibiera correctamente los datos y que el resultado generado respetara la estructura definida para el proyecto.

### 6. Pruebas de funcionamiento del Webhook

Una vez finalizada la configuración inicial, realicé una prueba para comprobar el funcionamiento del workflow mediante una solicitud enviada directamente desde la Terminal.

En el primer intento no obtuve una respuesta visible. Al revisar las ejecuciones dentro de n8n, observé que únicamente se había ejecutado el nodo Webhook, sin que continuara el procesamiento por los demás nodos.

A partir de esta observación, identifiqué que era necesario ejecutar el workflow completo para que la solicitud pudiera recorrer todas las etapas del flujo de trabajo.

Luego de realizar este ajuste, repetí la prueba utilizando el siguiente comando:

````bash
 curl -i -X POST http://localhost:5678/webhook-test/consultas \
 -H "Content-Type: application/json" \
-d '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
````

En esta oportunidad, todos los nodos se ejecutaron correctamente y se obtuvo una respuesta HTTP 200 OK.

El contenido devuelto fue el siguiente:

````json
 {
   "id": "consulta_001",
   "category": "institucion",
   "status": "resolved",
   "answer": "La atención administrativa del Centro Horizonte se realiza exclusivamente por correo electrónico a la dirección consultas@centrohorizonte.example.",
   "reason": null,
   "sources": ["institucion"]
}
````

### 7. Validación de la respuesta obtenida

Después de conseguir una respuesta satisfactoria, procedí a analizar el contenido devuelto y compararlo con la documentación institucional disponible.

Se comprobó que la respuesta proporcionada correspondiera con la información de referencia y que cumpliera con la estructura JSON establecida en la especificación técnica.

En particular, se verificaron los siguientes aspectos:
- id: coincidía con el identificador enviado originalmente.
- category: correspondía a la categoría institucional.
- status: indicaba que la consulta había sido resuelta.
- answer: contenía una respuesta basada en la documentación institucional.
- reason: presentaba el valor null, de acuerdo con las condiciones establecidas para una consulta resuelta.
- sources: incluía la fuente utilizada para elaborar la respuesta.

Esta comprobación permitió confirmar que, para el caso de prueba realizado, el workflow recibía la consulta, procesaba la información mediante Gemini y devolvía una respuesta válida a través del Webhook.

### 8. Publicación y preparación de los archivos del workflow

Una vez comprobado el funcionamiento mediante la consulta de prueba, procedí a publicar el workflow en n8n bajo el nombre de versión:

**v1.0 - Integración inicial**

Con esta publicación quedó habilitada la URL de producción correspondiente:

````
http://localhost:5678/webhook/consultas
````

Posteriormente, realicé una modificación en el nombre del archivo del workflow. El archivo original My workflow.json fue renombrado a workflow.json, de acuerdo con lo solicitado en la consigna.

También comprobé que el archivo no contuviera la clave API de Gemini, evitando incorporar credenciales privadas en los archivos que serían compartidos mediante GitHub.

### 9. Elaboración de la documentación técnica

Además de trabajar en la configuración del workflow, creé una carpeta denominada docs dentro del proyecto y, en su interior, el archivo diseno.md.

Para elaborar este documento utilicé como referencia la plantilla disponible en el proyecto, procurando organizar la información técnica necesaria para explicar el diseño y el funcionamiento de la solución implementada.

El documento incluyó los siguientes apartados:
- Problema y alcance de la solución: descripción del problema que busca resolver el sistema y los límites de su funcionamiento.
- Responsabilidades de Python, n8n y Gemini: explicación de la función que cumple cada componente dentro de la arquitectura.
- Recorrido de una consulta: descripción de las etapas que atraviesa una solicitud desde su recepción hasta la devolución de una respuesta.
- Estados de las consultas: explicación de los diferentes estados que puede presentar una consulta durante su procesamiento.
- Clasificación y fundamentación de las respuestas: descripción de cómo se organizan las consultas y cómo se justifica la información proporcionada.
- Comunicación entre los componentes: explicación del intercambio de información entre Python, n8n y Gemini.
- Persistencia de los resultados: descripción de cómo se conservan los resultados y la información generada.
- Manejo de errores: identificación y explicación de los mecanismos previstos para gestionar inconvenientes durante la ejecución.

El propósito de esta documentación fue dejar registrado el diseño de la solución y facilitar su comprensión por parte de los demás integrantes del equipo y de cualquier persona que necesite revisar el proyecto.

### 10. Revisión de cambios y actualización de GitHub

Antes de subir los archivos al repositorio, realicé una revisión de los cambios mediante el siguiente comando:

````bash
git status --short
````

Esta comprobación permitió identificar los archivos modificados y seleccionar únicamente aquellos que correspondían a la Tarea 3.

Se tuvo especial cuidado de no incorporar archivos temporales, resultados generados localmente ni modificaciones que no estuvieran relacionadas con la actividad desarrollada.

Una vez revisados los cambios, subí al repositorio de GitHub los siguientes archivos:
- workflow.json
- docs/diseno.md

La actualización quedó registrada mediante el siguiente commit:

Commit: 8fd6e75 – Tarea 3 - Workflow de consultas

De esta manera, los archivos correspondientes a esta etapa quedaron disponibles en el repositorio para que los demás integrantes pudieran acceder a ellos y revisar el trabajo realizado.

### 11. Aspectos pendientes y mejoras identificadas

Durante la revisión del prompt, identifiqué que algunas condiciones correspondientes a la política de respuesta establecida en la especificación técnica todavía no estaban expresadas de manera suficientemente explícita.

Por este motivo, se identificaron distintos aspectos que necesitan ser revisados y ajustados antes de considerar finalizada la Tarea 3.

Entre ellos se encuentran:

**a. Consultas que contienen varias preguntas**

Es necesario establecer cómo debe comportarse el sistema cuando una consulta incluye más de una pregunta y alguna de ellas no puede responderse utilizando la documentación institucional.

**b. Diferencia entre una negación explícita y la ausencia de información**

Se debe definir correctamente cómo distinguir entre una situación en la que la documentación niega expresamente algo y otra en la que simplemente no existe información suficiente para responder.

**c. Consultas ambiguas o fuera del alcance institucional**

Es necesario incorporar instrucciones específicas para identificar consultas que no sean claras, que estén fuera del ámbito de actuación de la institución o que requieran la intervención de una persona.

**d. Selección de la categoría principal**

También queda pendiente definir cómo debe seleccionarse la categoría principal cuando una consulta involucra diferentes temas o áreas institucionales.

Estos aspectos son importantes porque permiten establecer criterios más precisos para el comportamiento del modelo y evitar respuestas incorrectas o clasificaciones inadecuadas.

### 12. Resultado obtenido y estado de la tarea

Al finalizar esta instancia, se consiguió configurar y comprobar el funcionamiento inicial del workflow de consultas en n8n.

Se logró establecer la conexión con Gemini, verificar la disponibilidad de la documentación institucional, revisar la incorporación dinámica de los datos al prompt y realizar una consulta de prueba que recorrió correctamente todos los nodos del workflow.

También se comprobó que la respuesta obtenida cumpliera con la estructura JSON establecida y que la información proporcionada coincidiera con la documentación institucional.

Por otra parte, se publicó el workflow bajo la versión v1.0 - Integración inicial, se preparó el archivo workflow.json y se elaboró la documentación técnica en docs/diseno.md. Finalmente, ambos archivos fueron incorporados al repositorio de GitHub mediante el commit correspondiente.

Sin embargo, la tarea todavía requiere ajustes en la política de respuesta del modelo. Se identificaron condiciones de la especificación técnica que necesitan incorporarse explícitamente al prompt y verificarse mediante nuevas pruebas.

En conclusión, se completó la configuración inicial y la integración funcional del workflow, además de su documentación y publicación en GitHub. Queda pendiente perfeccionar las instrucciones del modelo, comprobar su comportamiento ante diferentes escenarios y actualizar el repositorio con la versión final de la implementación.

---

## TAREA 3 PARTE 2

**Responsable de la redacción:** Estefanie Marquisio

**Fecha:** 8/12/2026

**Hora:** 16:38

### 1. Motivo de la entrada

El objetivo de esta instancia fue completar la Tarea 3 mediante la revisión y adecuación del prompt de Basic LLM Chain, incorporando las condiciones de la política de respuesta establecidas en la especificación técnica.

Para ello, realicé diferentes pruebas que permitieron identificar comportamientos incorrectos y ajustar las instrucciones proporcionadas a Gemini.

### 2. Uso de inteligencia artificial

Sí, utilicé inteligencia artificial como herramienta de apoyo para resolver dudas técnicas, interpretar los resultados obtenidos y revisar las instrucciones del prompt.

### 3. Procedimiento de ejecución de las pruebas

Realicé solicitudes HTTP POST desde la Terminal utilizando la URL de prueba del Webhook de n8n.

El comando utilizado fue:

````
curl -i -X POST http://localhost:5678/webhook-test/consultas \
-H "Content-Type: application/json" \
-d '{"id":"prueba_001","question":"Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?"}'
````

Para cada prueba modifiqué el identificador y la pregunta correspondiente.

Durante el primer intento obtuve un error HTTP 404, debido a que el Webhook de prueba no estaba habilitado. Para solucionarlo, ejecuté previamente el workflow desde n8n antes de enviar cada solicitud.

### 4. Pruebas realizadas y modificaciones del prompt

**a. Consulta múltiple con información insuficiente**

Pregunta: ¿Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?

El resultado esperado era needs_review, debido a que una parte de la consulta no podía responderse mediante la documentación institucional.

Inicialmente obtuve resolved, ya que Gemini respondió sobre la edad mínima de inscripción, pero no disponía de información suficiente sobre los cursos presenciales.

Para corregir este comportamiento, modifiqué las reglas 3, 4 y 13 del prompt, estableciendo que todas las partes de una consulta deben poder responderse para considerarla resuelta.

Al repetir la prueba obtuve needs_review.

**b. Diferencia entre ausencia de información y negación explícita**

Pregunta: ¿Habrá cursos presenciales durante enero de 2027?

Inicialmente obtuve resolved, debido a que Gemini interpretó la ausencia de información como una respuesta negativa.

Modifiqué la regla 14 para establecer que la falta de información no constituye una negación explícita y que, en estos casos, corresponde derivar la consulta a revisión humana.

Al repetir la prueba obtuve needs_review.

**c. Consulta con una negación explícita**

Pregunta: ¿El certificado que entrega el Centro Horizonte equivale a un título universitario?

Obtuve resolved, indicando correctamente que la constancia digital no equivale a un título universitario.

Esta prueba permitió comprobar que una respuesta negativa puede considerarse resuelta cuando está respaldada explícitamente por la documentación institucional.

**d. Consulta ambigua**

Pregunta: ¿Cuánto dura el curso?

Obtuve needs_review, debido a que la pregunta no especificaba a cuál de los cursos hacía referencia.

**e. Consulta fuera del alcance institucional**

Pregunta: ¿Qué banco me recomiendan para solicitar un préstamo personal?

Obtuve needs_review, con categoría fuera_de_alcance, de acuerdo con el resultado esperado.

**f. Consulta que requiere intervención humana**

Pregunta: ¿Pueden gestionar un convenio de capacitación especial para mi empresa?

Inicialmente obtuve resolved, aunque la documentación establecía que este tipo de solicitudes debía gestionarse manualmente.

Modifiqué la regla 15 para indicar que las consultas que requieren intervención humana deben derivarse mediante needs_review.

Al repetir la prueba, el estado fue correcto, pero la categoría asignada fue fuera_de_alcance.

Por este motivo, modifiqué también la regla 16, estableciendo que una consulta que requiere intervención humana no necesariamente está fuera del ámbito institucional.

Finalmente, obtuve needs_review con categoría institucion.

**g. Consulta múltiple con información suficiente**

Pregunta: ¿Qué requisitos debo cumplir para inscribirme en Programación Inicial y necesito experiencia laboral previa?

Obtuve resolved, ya que ambas preguntas podían responderse utilizando la documentación institucional.

### 5. Repetición de las pruebas

Después de realizar las modificaciones, repetí las primeras cinco pruebas para comprobar que los ajustes no afectaran negativamente los comportamientos que ya eran correctos.

Los estados obtenidos coincidieron con los esperados.

El prompt quedó conformado por 17 reglas, incluyendo instrucciones específicas sobre consultas múltiples, ausencia de información, ambigüedad, intervención humana y selección de categorías.

### 6. Actualización del workflow y de la documentación

Una vez realizadas las comprobaciones, publiqué el workflow actualizado en n8n bajo el nombre:

v1.1 - Política de respuesta

Posteriormente, exporté el archivo workflow.json y actualicé docs/diseno.md, incorporando las modificaciones realizadas y las decisiones adoptadas durante las pruebas.

### 7. Resultado obtenido

Se completaron los ajustes identificados durante la primera parte de la Tarea 3.

Las pruebas permitieron comprobar el comportamiento del workflow ante diferentes tipos de consultas y corregir los errores encontrados en la aplicación de la política de respuesta.

Los archivos workflow.json y docs/diseno.md quedaron actualizados en el repositorio de GitHub.

---

## TAREA 4

**Responsable de la redacción:** Estefanie Marquisio

**Fecha:** 11/12/2026

**Hora de inicio:** 00:20

### 1. Motivo de la entrada

El objetivo de esta instancia fue comprobar el funcionamiento integrado del sistema, verificando la comunicación entre Python, n8n y Gemini, el almacenamiento de los resultados, la persistencia de las consultas procesadas y la incorporación de nuevas consultas.

### 2. Uso de inteligencia artificial

Sí, utilicé inteligencia artificial como herramienta de apoyo para interpretar los errores encontrados, resolver dudas técnicas y revisar los comandos necesarios para realizar las comprobaciones.

### 3. Verificación de la configuración inicial

Comencé revisando la configuración del procesador, el estado del contenedor de n8n y los archivos disponibles mediante los siguientes comandos:

````
cat config.json
docker compose ps
ls -l data/
ls inbox/
````

Comprobé que el procesador estaba configurado con la URL de producción del Webhook:

http://127.0.0.1:5678/webhook/consultas

También verifiqué que no existía un archivo de estado al comenzar las pruebas.

### 4. Verificación del Webhook de producción

Realicé una solicitud HTTP POST mediante el siguiente comando:

````
curl -i -X POST http://127.0.0.1:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
````

Inicialmente obtuve un error HTTP 500.

Ingresé a la sección Executions de n8n y comprobé que el nodo Read/Write Files from Disk presentaba el siguiente mensaje:

No file(s) found

Para investigar el problema, verifiqué la disponibilidad de la documentación institucional mediante:

````
ls -l knowledge/
docker compose exec n8n ls -l /files/knowledge/
````

El archivo knowledge_base.md se encontraba disponible localmente, pero no aparecía dentro del contenedor de Docker.

Posteriormente, revisé la configuración y los montajes del contenedor:

````
cat compose.yaml
docker inspect gestor-de-consultas-n8n-1 --format '{{json .Mounts}}'
````

Como la configuración era correcta, procedí a recrear el contenedor:

````
docker compose up -d --force-recreate
````

Verifiqué nuevamente su funcionamiento mediante:

````
docker compose ps
docker compose exec n8n ls -l /files/knowledge/
````

El contenedor presentó estado healthy y el archivo knowledge_base.md volvió a estar disponible.

Al repetir la solicitud inicial obtuve HTTP 200 OK, estado resolved y una respuesta respaldada por la documentación institucional.

### 5. Primera ejecución completa del sistema

Una vez solucionado el inconveniente, ejecuté el procesador mediante:

````
python3.12 processor.py
````

La carpeta inbox contenía las doce consultas originales y dos archivos adicionales correspondientes a una consulta vacía y una consulta con contenido incorrecto.

El resultado obtenido fue:
- 13 consultas procesadas.
- 0 consultas omitidas.
- 1 consulta con error.

De las consultas procesadas, ocho obtuvieron el estado resolved y cinco el estado needs_review.

El error correspondió al archivo pruebavacio.txt, que no contenía una pregunta.

### 6. Verificación del almacenamiento de resultados

Comprobé la creación y el contenido del archivo state.json mediante los siguientes comandos:

````
ls -l data/
cat data/state.json
````

El archivo generado tenía un tamaño de 5025 bytes y contenía los catorce registros correspondientes a los archivos de entrada.

De esta manera, comprobé que los resultados recibidos desde n8n se almacenaban correctamente.

### 7. Verificación de la persistencia

Ejecuté nuevamente el procesador sin modificar el archivo state.json:

````
python3.12 processor.py
````

El resultado obtenido fue:
- 0 consultas procesadas.
- 13 consultas omitidas.
- 1 consulta con error.

Esta prueba permitió comprobar que las consultas con estado resolved o needs_review no se procesaban nuevamente.

La consulta vacía volvió a evaluarse y conservó el estado error, sin enviarse a n8n.

### 8. Incorporación de una nueva consulta

Para comprobar que el sistema permitía incorporar nuevas consultas sin repetir las anteriores, creé el archivo consulta_013.txt dentro de la carpeta inbox.

La pregunta incorporada fue:

¿El certificado que entrega el Centro Horizonte equivale a un título universitario?

Ejecuté nuevamente el procesador:

````
python3.12 processor.py
````

El resultado obtenido fue:
- 1 consulta procesada.
- 13 consultas omitidas.
- 1 consulta con error.

Para verificar el resultado almacenado utilicé el siguiente comando:

````
python3.12 -c 'import json;
print(json.dumps(json.load(open("data/state.json"))
["consulta_013"], indent=2, ensure_ascii=False))'
````

La respuesta obtenida fue:

````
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
````

También ingresé a la sección Executions de n8n, donde comprobé que la ejecución realizada a las 00:30:20 había finalizado correctamente.

En el nodo Webhook verifiqué la recepción del identificador consulta_013, la pregunta correspondiente, el envío desde Python y el uso de la URL de producción.

### 9. Documentación de las pruebas

Creé el archivo docs/pruebas.md, utilizando como referencia la plantilla disponible en el proyecto y conservando la información que ya se encontraba registrada.

Incorporé los siguientes aspectos:
- Versiones de las herramientas utilizadas.
- Configuración del entorno.
- Comandos ejecutados.
- Resultados esperados y obtenidos.
- Verificación del almacenamiento y la persistencia.
- Procesamiento de una nueva consulta.
- Problema técnico encontrado durante la integración y su solución.

La información se organizó mediante apartados y subtítulos para facilitar su lectura.

### 10. Actualización del archivo README.md

Revisé el contenido existente del README.md e incorporé las instrucciones de configuración, ejecución y reproducción de las pruebas, conservando la información previamente elaborada por el equipo.

Agregué los procedimientos correspondientes a:
- Descarga del repositorio.
- Inicio y verificación del contenedor de n8n.
- Importación y publicación del workflow.
- Configuración de la credencial de Gemini y selección del modelo.
- Configuración del archivo config.json.
- Ejecución del procesador.
- Consulta de los resultados almacenados.
- Reproducción de las pruebas de persistencia y procesamiento de nuevas consultas.

También incorporé un enlace al archivo docs/pruebas.md para facilitar la consulta de los resultados y las evidencias de integración.

### 11. Revisión de cambios y actualización de GitHub

Antes de subir los archivos al repositorio, revisé las modificaciones mediante:

````
git status --short
git diff -- README.md
````

Posteriormente, seleccioné únicamente los archivos correspondientes a la Tarea 4:

````
git add README.md docs/pruebas.md inbox/consulta_013.txt
git diff --cached --stat
````

Comprobé que los tres archivos seleccionados eran los correctos y procedí a guardar y subir los cambios mediante:

````
git commit -m "Tarea 4 - Integración y documentación de pruebas"
git push origin main
````

La actualización se realizó correctamente y quedó registrada mediante el siguiente commit:

Commit: 0a825c7 – Tarea 4 - Integración y documentación de pruebas.

### 12. Resultado obtenido y estado de la tarea

Al finalizar esta instancia, se comprobó el funcionamiento integrado de Python, n8n y Gemini, así como el almacenamiento de las respuestas en el archivo state.json.

También se verificó que el sistema conserva los resultados entre ejecuciones, evita reprocesar las consultas finalizadas y permite incorporar nuevas consultas sin afectar los registros anteriores.

Se completó la documentación de las pruebas de integración en docs/pruebas.md y se incorporaron al README.md las instrucciones necesarias para configurar, ejecutar y reproducir el funcionamiento del sistema.

Finalmente, los archivos correspondientes a esta actividad quedaron disponibles en el repositorio de GitHub, dando por finalizada la Tarea 4.

---

## TAREA 5 – PARTE 1

**Responsable de la redacción:** Estefanie Marquisio

**Fecha:** 12/12/2026

**Hora de inicio:** 19:26

### 1. Motivo de la entrada

Realizar las comprobaciones técnicas solicitadas, evaluar los resultados de las doce consultas originales e identificar una posible mejora del sistema.

### 2. Uso de inteligencia artificial

Sí, utilicé inteligencia artificial como apoyo para revisar los tests existentes, resolver dudas técnicas, preparar las pruebas y analizar los resultados.

### 3. Inicio del entorno de trabajo

Inicié Docker y verifiqué el funcionamiento de n8n:

````
docker compose up -d
docker compose ps
````

El contenedor presentó estado healthy. Ingresé a n8n y comprobé que el workflow continuaba publicado.

### 4. Respaldo de los resultados iniciales

Generé una copia del archivo de estado de la tarea 4 para utilizar sus resultados como línea de base:

````
cp data/state.json /tmp/gestor-state-baseline.json
ls -l /tmp/gestor-state-baseline.json
````

La copia se generó correctamente, sin modificar el archivo original.

### 5. Revisión y ejecución de los tests existentes

Revisé las pruebas automatizadas mediante:

````
ls -l tests/
cat tests/test_processor.py
````

Identifiqué ocho tests que contemplaban:
- Aceptación de respuestas válidas.
- Identificador incorrecto.
- Fuentes duplicadas.
- Respuestas incoherentes con el estado needs_review.
- Carpeta de consultas vacía.
- Consulta vacía.
- Persistencia entre ejecuciones.
- Archivo de estado corrupto.

Ejecuté las pruebas:

````
python3.12 -m unittest discover -s tests -v
````

Resultado:

````
Ran 8 tests in 0.004s
OK
````

Las ocho pruebas finalizaron correctamente. De las cinco comprobaciones técnicas obligatorias, únicamente quedó pendiente el fallo de conexión con n8n.

### 6. Prueba de fallo de conexión con n8n

Revisé el manejo de errores de conexión en los archivos:

````
cat http_client.py
cat processor.py
````

Para realizar la prueba sin afectar los archivos originales, creé un entorno temporal:

````
mkdir -p /tmp/gestor-prueba-conexion/inbox
cp data/state.json /tmp/gestor-prueba-conexion/state.json
echo "¿El curso Programación Inicial es gratuito?" > /tmp/gestor-prueba-conexion/inbox/prueba_conexion.txt
````

Generé una configuración con un puerto incorrecto para provocar intencionalmente un fallo de conexión:

````
cat > /tmp/gestor-prueba-conexion/config.json <<'EOF'
{
  "webhook_url": "http://127.0.0.1:5679/webhook/consultas",
  "inbox_dir": "inbox",
  "state_file": "state.json"
}
EOF
````

Ejecuté:

````
python3.12 processor.py --config /tmp/gestor-prueba-conexion/config.json
````

Resultado esperado: registro de la consulta con estado error y conservación de los resultados anteriores.

**Resultado obtenido:**

````
[ERROR] prueba_conexion: No se pudo leer la respuesta del
Webhook: <urlopen error [Errno 61] Connection refused>
Resumen: 0 procesadas, 0 omitidas, 1 con error.
````

### 7. Recuperación de la conexión

Corregí el puerto y ejecuté nuevamente el procesador:

````
sed -i '' 's/5679/5678/g' /tmp/gestor-prueba-conexion/config.json
python3.12 processor.py --config /tmp/gestor-prueba-conexion/config.json
````

Resultado esperado: procesamiento correcto de la consulta pendiente.

**Resultado obtenido:**

````
[OK] prueba_conexion: resolved.
Resumen: 1 procesadas, 0 omitidas, 0 con error.
````

### 8. Verificación de los registros anteriores

Comparé los archivos de estado mediante:

````
python3.12 - <<'PY'
import json
with open("/tmp/gestor-state-baseline.json") as f:
    original = json.load(f)
with open("/tmp/gestor-prueba-conexion/state.json") as f:
    actual = json.load(f)
print("Registros originales:", len(original))
print("Registros actuales:", len(actual))
print("Registros anteriores intactos:", all(
    actual.get(k) == v for k, v in original.items()
))
print(json.dumps(actual["prueba_conexion"], indent=2, ensure_ascii=False))
PY
````

Resultado:

````
Registros originales: 15
Registros actuales: 16
Registros anteriores intactos: True
````

Respuesta obtenida:

````
{
  "id": "prueba_conexion",
  "category": "cursos",
  "status": "resolved",
  "answer": "Sí, el curso Programación Inicial es gratuito.",
  "reason": null,
  "sources": ["cursos"]
}
````

Comprobé que el sistema recuperó la consulta pendiente y conservó los quince registros anteriores.

Con esto quedaron realizadas las cinco comprobaciones técnicas obligatorias.

### 9. Evaluación de las doce consultas originales

Consulté la documentación institucional, las preguntas originales y los resultados de la tarea 4:

````
cat knowledge/knowledge_base.md
for archivo in inbox/consulta_0{01..12}.txt; do
    echo "=== $archivo ==="
    cat "$archivo"
    echo
done
cat /tmp/gestor-state-baseline.json
````

Evalué el cumplimiento del contrato JSON, el contenido, las fuentes y los estados asignados.
- Consulta 001: correcta, aunque incluye una fuente innecesaria.
- Consulta 002: horarios correctos.
- Consulta 003: requisitos de inscripción correctos.
- Consulta 004: gratuidad del curso confirmada.
- Consulta 005: requisitos y entrega de la constancia correctos.
- Consulta 006: contacto administrativo correcto.
- Consulta 007: respuesta correcta, aunque podría aclarar los conocimientos previos.
- Consulta 008: gratuidad y certificación correctamente informadas.
- Consulta 009: derivación correcta, aunque presenta un motivo repetitivo.
- Consulta 010: derivación correcta por falta de información sobre cuotas.
- Consulta 011: derivación correcta por falta de información.
- Consulta 012: derivación correcta por ambigüedad.

Resultado general:
- 8 consultas resolved.
- 4 consultas needs_review.
- 0 errores técnicos.
- 12 respuestas que cumplen el contrato JSON.
- 12 estados correctamente asignados.

### 10. Pruebas de consultas en diferentes idiomas

Para justificar una posible mejora multilingüe, realicé tres pruebas antes de modificar el workflow.

**Prueba 1 – Inglés**

Resultado esperado: estado resolved y respuesta en inglés.

````
curl -s -X POST http://127.0.0.1:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"idioma_001","question":"Is the Introduction to Programming course free?"}'
````

**Resultado obtenido:**

````
{
  "id": "idioma_001",
  "category": "cursos",
  "status": "resolved",
  "answer": "Sí, el curso de Programación Inicial es gratuito.",
  "reason": null,
  "sources": ["cursos"]
}
````

**Prueba 2 – Portugués**

Resultado esperado: estado resolved y respuesta en portugués con el correo administrativo.

````
curl -s -X POST http://127.0.0.1:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"idioma_002","question":"Como posso entrar em contato com a administração?"}'
````

**Resultado obtenido:**

````
{
  "id": "idioma_002",
  "category": "institucion",
  "status": "resolved",
  "answer": "La atención administrativa del Centro Horizonte se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.",
  "reason": null,
  "sources": ["institucion"]
}
````

**Prueba 3 – Francés**

Resultado esperado: estado needs_review, answer con valor null y motivo de derivación en francés.

````
curl -s -X POST http://127.0.0.1:5678/webhook/consultas \
-H "Content-Type: application/json" \
-d '{"id":"idioma_003","question":"Y aura-t-il des cours en présentiel en janvier 2027?"}'
````

**Resultado obtenido:**

````
{
  "id": "idioma_003",
  "category": "calendario",
  "status": "needs_review",
  "answer": null,
  "reason": "La documentación indica que no hay fechas de inicio anunciadas para enero de 2027, lo cual representa una falta de información y no una respuesta negativa explícita.",
  "sources": ["calendario"]
}
````

Conclusión: el sistema interpreta correctamente las tres consultas, pero genera las respuestas y los motivos de derivación en español.

### 11. Propuesta de mejora

A partir de los resultados obtenidos, propuse incorporar un nodo de detección de idioma en n8n y adaptar el prompt principal para que los campos answer y reason se redacten en el idioma de la consulta, manteniendo el contrato JSON.

Esta modificación permitiría incorporar una funcionalidad multilingüe, aunque requeriría una llamada adicional a Gemini por consulta.

### 12. Respaldo de las pruebas

Guardé las evidencias fuera de la carpeta temporal para conservarlas hasta la próxima instancia de trabajo:

````
mkdir -p ~/Documents/Respaldo-Tarea-5
cp /tmp/gestor-state-baseline.json ~/Documents/Respaldo-Tarea-5/
cp -R /tmp/gestor-prueba-conexion ~/Documents/Respaldo-Tarea-5/
````

### 13. Resultado obtenido y estado de la tarea

Se completaron las cinco comprobaciones técnicas obligatorias, se evaluaron las doce consultas originales y se justificó una propuesta de mejora relacionada con el idioma.

No se modificaron archivos del repositorio ni el workflow, por lo que no fue necesario realizar un commit ni subir cambios a GitHub.

Queda pendiente implementar la mejora, comparar los resultados antes y después y completar el archivo docs/pruebas.md.

La tarea 5 permanece en desarrollo.

---

## TAREA 5 – PRUEBAS, EVALUACIÓN Y MEJORA DEL SISTEMA

**Responsable de la redacción:** Estefanie Marquisio

**Fecha:** 12, 13 y 14 de diciembre de 2026.

### 1. Motivo de la entrada

El objetivo de esta etapa fue evaluar el funcionamiento del gestor de consultas mediante diferentes casos de prueba, verificar el tratamiento de errores y realizar una mejora a partir de los resultados obtenidos.

Además, se buscó comprobar que la mejora implementada no afectara el funcionamiento previamente alcanzado.

### 2. Uso de inteligencia artificial

Durante esta etapa utilicé ChatGPT como herramienta de apoyo para resolver dudas técnicas, interpretar los errores encontrados, evaluar alternativas para implementar una mejora en el workflow y organizar la documentación de las pruebas realizadas.

### 3. Preparación del entorno y pruebas unitarias

El día 12 de diciembre inicié el entorno de trabajo desde la terminal de Visual Studio Code mediante los comandos:

````
docker compose up -d
docker compose ps
````

Comprobé que el contenedor de n8n se encontraba funcionando correctamente y accedí a la interfaz mediante http://localhost:5678.

Antes de realizar nuevas pruebas, generé una copia del archivo de estado para conservar los resultados anteriores y utilizarlos posteriormente como referencia:

````
cp data/state.json /tmp/gestor-state-baseline.json
````

Revisé los archivos tests/test_processor.py, processor.py y http_client.py para identificar las situaciones contempladas por el sistema y aquellas que requerían comprobaciones adicionales.

Ejecuté las pruebas unitarias mediante:

````
python3.12 -m unittest discover -s tests -v
````

Se ejecutaron ocho pruebas, todas con resultados satisfactorios. Estas permitieron verificar la validación del contrato JSON, el tratamiento de consultas vacías, la omisión de consultas finalizadas y la conservación de un archivo de estado corrupto, entre otros aspectos.

### 4. Pruebas de conexión, recuperación y persistencia

Preparé un entorno de prueba independiente dentro de la carpeta temporal /tmp/gestor-prueba-conexion, donde copié el archivo de estado existente, creé una consulta de prueba y generé un archivo de configuración.

Para provocar intencionalmente un fallo de conexión, configuré el puerto 5679 en lugar del puerto 5678, utilizado por n8n.

Ejecuté:

````
python3.12 processor.py --config /tmp/gestor-prueba-conexion/config.json
````

El sistema detectó el inconveniente y devolvió el mensaje Connection refused, registrando un error sin procesar la consulta.

Posteriormente, corregí el puerto mediante:

````
sed -i '' 's/5679/5678/g' /tmp/gestor-prueba-conexion/config.json
````

Volví a ejecutar el procesador y obtuve una respuesta con estado resolved, sin errores.

Mediante un código en Python, comparé los archivos de estado y comprobé que los 15 registros anteriores permanecían intactos y que se había incorporado correctamente el nuevo registro.

Esta prueba permitió verificar la capacidad del sistema para registrar errores, conservar la información existente y recuperar consultas pendientes.

### 5. Evaluación de consultas e identificación de una mejora

Revisé las doce consultas originales, la documentación institucional contenida en knowledge/knowledge_base.md y las respuestas almacenadas en el archivo de estado.

Evalué las categorías, los estados, las respuestas, los motivos de derivación, las fuentes utilizadas y el cumplimiento del contrato JSON.

De las doce consultas originales, ocho obtuvieron el estado resolved y cuatro el estado needs_review. También revisé los casos adicionales utilizados anteriormente, identificando algunos aspectos menores relacionados con la precisión de las fuentes y la redacción de determinadas respuestas.

Durante esta evaluación consideré la posibilidad de que el Centro Horizonte recibiera consultas en otros idiomas. Para comprobar el comportamiento del sistema, realicé tres consultas directamente al webhook mediante curl, utilizando inglés, portugués y francés.

En los tres casos, el sistema interpretó correctamente las preguntas y respetó el contrato JSON. Sin embargo, todas las respuestas fueron generadas en español.

A partir de estos resultados, decidí incorporar soporte multilingüe, procurando mantener las reglas de resolución y la estructura de respuesta existentes.

### 6. Implementación del soporte multilingüe

El día 13 de diciembre comencé a realizar modificaciones en el workflow de n8n.

**Detección de idioma**

Incorporé un nodo Basic LLM Chain, denominado Detect Language, después del nodo Webhook, junto con un nodo Google Gemini Chat Model.

Utilicé el modelo gemini-3.5-flash-lite y configuré un prompt para identificar el idioma principal de la consulta y devolver únicamente su código según la norma ISO 639-1.

Comprobé mediante pruebas individuales que el nodo identificaba correctamente los idiomas.

**Primer intento y dificultades encontradas**

Inicialmente, incorporé una regla adicional al prompt principal para que los campos answer y reason se generaran en el idioma detectado.

La prueba en inglés fue satisfactoria, pero algunas respuestas en portugués y francés continuaron generándose en español.

Realicé ajustes en la regla e incorporé temporalmente un mensaje de sistema para reforzar la instrucción. Sin embargo, los inconvenientes persistieron, principalmente en las pruebas en francés.

Por este motivo, descarté esta alternativa y restablecí el prompt principal con sus 17 reglas originales.

**Implementación de un nodo independiente de traducción**

Incorporé un nuevo nodo Basic LLM Chain, denominado Translate Response, junto con su correspondiente modelo de Gemini.

Configuré un prompt para traducir únicamente el contenido del campo answer o reason, conservando el significado original y sin modificar la decisión tomada por el sistema.

También modifiqué la expresión del nodo Respond to Webhook para sustituir únicamente el campo correspondiente por el texto traducido, manteniendo intactos los demás campos del JSON.

Realicé nuevamente la prueba en francés y obtuve un resultado satisfactorio.

**Incorporación de una condición**

Para evitar traducciones innecesarias, incorporé un nodo If después del nodo principal, configurado para comprobar si el idioma detectado era diferente de es.

Cuando la consulta se encuentra en español, la respuesta se envía directamente al webhook. En caso contrario, pasa previamente por el nodo de traducción.

Finalmente, adapté la expresión del nodo Respond to Webhook para contemplar ambas posibilidades.

### 7. Pruebas finales y de regresión

Realicé nuevas pruebas utilizando consultas en los cuatro idiomas.

Durante algunas ejecuciones obtuve errores HTTP 404, debido a que el webhook de prueba requería activar nuevamente la ejecución del workflow antes de enviar cada consulta. Una vez identificada esta situación, pude continuar con las pruebas.

Los resultados finales fueron:

| Idioma | Consulta | Estado obtenido |
| --- | --- | --- |
| Español | Costo de Programación Inicial | resolved |
| Inglés | Costo de Programación Inicial | resolved |
| Portugués | Contacto administrativo | resolved |
| Francés | Cursos presenciales en enero de 2027 | needs_review |

Las cuatro consultas fueron respondidas en el idioma correspondiente y respetaron el contrato JSON.

Posteriormente, publiqué el workflow con el nombre v1.2 - Soporte multilingüe.

Para realizar las pruebas de regresión, preparé un entorno independiente dentro de la carpeta /tmp/gestor-prueba-multilingue, donde copié las doce consultas originales y generé un archivo de configuración con un archivo de estado independiente.

Ejecuté:

````
python3.12 processor.py --config /tmp/gestor-prueba-multilingue/config.json
````

En la primera ejecución se procesaron nueve consultas correctamente y tres presentaron errores HTTP 500.

Al revisar el historial de ejecuciones de n8n, identifiqué el siguiente mensaje:

The service is receiving too many requests from you.

El inconveniente estaba relacionado con un exceso de solicitudes al servicio de Gemini.

Volví a ejecutar el procesador utilizando la misma configuración. En esta oportunidad, las nueve consultas finalizadas fueron omitidas y las tres pendientes se procesaron correctamente, sin nuevos errores.

### 8. Evaluación de resultados y limitaciones

Comparé los resultados obtenidos antes y después de implementar la mejora.

| Resultado | Antes | Después |
| --- | --- | --- |
| Consultas evaluadas | 12 | 12 |
| Consultas resolved | 8 | 8 |
| Consultas needs_review | 4 | 4 |
| Errores pendientes | 0 | 0 |

Las doce consultas conservaron sus categorías y estados originales, respetaron el contrato JSON y fueron respondidas en español.

Observé algunas variaciones en la redacción y en las fuentes seleccionadas, las cuales también pueden estar relacionadas con la variabilidad propia del modelo de inteligencia artificial.

Identifiqué dos limitaciones principales:
- El aumento de solicitudes a Gemini puede provocar errores temporales durante el procesamiento de varias consultas consecutivas.
- El modelo puede traducir nombres oficiales de los cursos, a pesar de que el prompt indica conservarlos.

Decidí mantener la mejora, ya que permitió responder en los cuatro idiomas evaluados sin alterar las categorías ni los estados de las consultas originales.

No fue necesario modificar los archivos processor.py ni http_client.py.

### 9. Documentación, respaldo y actualización de GitHub

Generé una carpeta en el escritorio denominada respaldo-tarea5, donde conservé la copia del archivo de estado original y las carpetas correspondientes a las pruebas de conexión y regresión.

Durante la noche del 13 de diciembre retomé el trabajo para completar el archivo docs/pruebas.md, incorporando los resultados esperados y obtenidos, las conclusiones, los inconvenientes encontrados y las limitaciones identificadas.

El documento quedó organizado en trece apartados de pruebas.

También exporté el workflow actualizado desde n8n en formato JSON. Antes de incorporarlo al repositorio, revisé su contenido y eliminé las referencias internas a mis credenciales de Gemini y los metadatos de mi instancia local como medida preventiva.

Mediante un código en Python, actualicé el archivo workflow.json y comprobé que conservaba los once nodos, sin referencias a las credenciales ni metadatos de la instancia.

Durante las primeras horas del 14 de diciembre, preparé los archivos para actualizar el repositorio:

````
git add docs/pruebas.md workflow.json
git diff --cached --stat
git diff --cached --check
git status --short
````

Una vez verificados los cambios, ejecuté:

````
git commit -m "Tarea 5 - Pruebas y soporte multilingüe"
git push origin main
````

El commit se realizó correctamente con el identificador 31ef096, actualizando los dos archivos en GitHub, sin incluir archivos temporales ni el archivo de estado local.

### 10. Resultado obtenido

Finalicé satisfactoriamente la etapa de pruebas, evaluación y mejora del gestor de consultas.

Comprobé el tratamiento de errores, la persistencia de los datos, la recuperación de consultas pendientes y el cumplimiento del contrato JSON.

Además, incorporé soporte multilingüe al workflow de n8n y verifiqué mediante pruebas de regresión que esta mejora no alterara las categorías ni los estados de las doce consultas originales.

Los resultados, las dificultades, las decisiones tomadas y las limitaciones quedaron documentados en docs/pruebas.md, y los archivos actualizados fueron incorporados correctamente al repositorio de GitHub.

## Tarea 6: preparación para la entrega

**Fecha:** 14/12/2026

**Responsable de la redacción:** Mateo Camejo

**Hora:** 20:00

**Motivo de la entrada**: 
El objetivo de esta instancia fue realizar la actualización de la documentación del proyecto y completar los requerimientos correspondientes a la tarea 6, dejando el repositorio limpio y listo para la entrega final y la defensa programada para el día siguiente.

**Uso de inteligencia artificial**: 
N/A

**Acciones realizadas en el proyecto**: 
Durante esta instancia se llevaron a cabo las siguientes tareas de documentación, limpieza del repositorio y coordinación del equipo:
- Actualización del archivo README.md: se completó la información solicitada para reemplazar en la plantilla original y se incorporaron las limitaciones conocidas del sistema identificadas por el equipo.
- Mejora visual del funcionamiento: se actualizó la descripción del funcionamiento del sistema incorporando una representación gráfica más clara.
- Enlaces y referencias: se vincularon los archivos correspondientes dentro de la documentación.
- Limpieza del repositorio: se eliminaron los archivos de plantillas e instrucciones auxiliares conforme a lo indicado en la tarea 6.
- Coordinación con el equipo: se estableció comunicación con los integrantes para ultimar los detalles pendientes de cara a la entrega final y la defensa del día siguiente.

**Problemas encontrados**:
No se reportaron bloqueos técnicos críticos en esta etapa; el trabajo se centró en completar la información pendiente, verificar los enlaces y dejar el repositorio ordenado según los criterios de la tarea 6 y la cercanía de la entrega y la defensa.

**Soluciones implementadas**: 
Se revisaron las consignas de la tarea 6 y el estado delrepositorio para aplicar los cambios de forma ordenada, depurando los archivos innecesarios y coordinando directamente con el equipo los últimos ajustes pendientes. 
**Resultado obtenido**:
La documentación del proyecto y el repositorio quedaron actualizados y depurados según los lineamientos de la tarea 6, y el equipo quedó coordinado para avanzar en los preparativos finales rumbo a la entrega y la defensa de mañana.

## Arreglo rápido

**Fecha:** 14/12/2026

**Responsable de la redacción:** Mateo Camejo

**Hora:** 23:12

**Motivo de la entrada**:
Arreglo de error rápido.

**Descripción**:
Al hacer pruebas antes de la entrega final, se encontraron errores a la hora de que Gemini procesara las consultas, más específicamente, el error 500, causado por realizar muchas consultas al modelo en poco tiempo.

**Acciones realizadas en el proyecto**:
Se importó la función time a processor.py y en la función process_inbox se agregó un float llamado delay_seconds de valor 3.5 el cual se llama al final de la función para que, antes de volver a ser ejecutada, haya un delay de 3.5 segundos y así no saturar a Gemini.

**Uso de inteligencia artificial**:
Si, para lograr encontrar una forma de añadir un retraso a las consultas, no para la idea en sí misma.

## Últimos detalles

**Fecha:** 14/12/2026

**Responsable de la redacción:** Estefanie Marquisio

**Hora:** 23:40

### 1. Incorporación de la bitácora al repositorio

Convertí la bitácora al formato Markdown y la incorporé en `docs/bitacora.md`.

Durante este proceso tuve dificultades con Git, por lo que realicé una copia de respaldo y cloné nuevamente el repositorio.

También ajusté la imagen incluida en la bitácora, alojándola directamente en GitHub para evitar tener un archivo adicional.

### 2. Comprobación del funcionamiento del sistema

Recreé el contenedor de Docker para que utilizara la nueva carpeta del repositorio y comprobé nuevamente el funcionamiento de n8n y Python.

Ejecuté las consultas y obtuve los siguientes resultados:

- 9 consultas resueltas.
- 5 consultas derivadas a revisión humana.
- 1 error correspondiente a la consulta vacía.

Durante la ejecución aparecieron cuatro errores HTTP 500 debido al límite de solicitudes de Gemini. Esperé unos minutos y ejecuté nuevamente el programa, logrando recuperar las consultas que habían fallado sin perder los registros anteriores.

Para estas pruebas reutilicé el workflow y las credenciales de n8n que ya tenía configurados.

### 3. Incorporación de la presentación

Creé la carpeta `presentacion` y su archivo `README.md`, incluyendo el enlace a la presentación del equipo y las instrucciones para realizar la demostración del sistema.

Publiqué los cambios en GitHub y comprobé que el enlace estuviera incluido en el README principal.

### 4. Actualización del repositorio

Actualicé mi repositorio local y comprobé que se había incorporado una pausa de 3,5 segundos entre las consultas para reducir los errores asociados al límite de solicitudes de Gemini.

