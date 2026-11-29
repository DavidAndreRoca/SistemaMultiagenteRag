# Guion del prototipo (5 minutos)

Recorrido del estudiante con el sistema completo: carga su borrador, recibe revisiones de estructura, metodología y redacción, busca evidencia, verifica sus referencias, decide sobre cada resultado, aporta una fuente cuando el corpus no alcanza y consulta su historial. Los datos son ficticios y provisionales, sin revisión humana (ESTADO, apartados 24 y 35).

## Antes de la presentación (unos 20 minutos)

1. Con internet, en PowerShell, desde la raíz del repositorio:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\scripts\prototipo.ps1
   ```

   Abre Docker Desktop si hace falta, levanta todo y crea un caso limpio para hoy. Al final muestra la cuenta del estudiante (por ejemplo `DEMO-04-1`) y abre el navegador en http://127.0.0.1:5173. La contraseña está en `datos\demo\credenciales.txt`: no proyecte ese archivo.
2. Entre con esa cuenta y, en el **Panel del caso**, cargue `docs\demo\borrador-demostracion.docx` en el hito **Avance 1**.
3. Deje pedidas las revisiones lentas (con el modelo gratuito tardan de 1 a 4 minutos cada una; pídalas una tras otra y espere a que todas digan "Entregada" en **Sus solicitudes**):
   - **Revisar la estructura de una sección**: `1. Introducción`;
   - **Revisar la metodología de una sección**: `2. Método`;
   - **Proponer una redacción para un párrafo**: el de `3. Discusión` que empieza con "Como todos saben";
   - **Preparar el plan de tarea del hito**: `Avance 1`;
   - **Buscar evidencia**: *¿Los estudiantes universitarios usan ChatGPT para mejorar su escritura académica?*
4. Cierre sesión. Si algo falla: `docker compose logs api trabajador --tail 50`.

## En vivo

| Minuto | Qué hacer | Qué decir |
|---|---|---|
| 0:00 | Pantalla de inicio de sesión. Entre con la cuenta de hoy | Cada estudiante (caso) tiene su cuenta y solo ve lo suyo. Sin datos personales: el código es ficticio. |
| 0:20 | **Panel del caso**: muestre la versión vigente, **Sus solicitudes** con su etiqueta y **Qué puede pedir** con sus ejemplos | Seis tipos de pedido, cada uno atendido por su agente: estructura, metodología, redacción, plan, evidencia y referencias. El orquestador envía cada pedido al agente que corresponde. |
| 0:50 | **Buscar evidencia**: escriba *Redacta mi introducción* | Se rechaza con el motivo y un ejemplo de lo que sí se puede pedir. El sistema no escribe por el estudiante. |
| 1:10 | En **Sus solicitudes**, abra la **Búsqueda de evidencia** ya entregada. Despliegue una cita (F1) | Cada afirmación cita fragmentos. Al desplegar se ven el texto exacto, el documento con autores y año, la sección, la página y el enlace de acceso abierto. La referencia la arma el sistema desde el registro bibliográfico, nunca el modelo. |
| 1:40 | Señale la **etiqueta** ("Verificada" o "Con advertencias") y, abajo, **Su decisión**: elija **La acepto** | Antes de entregar se aplican hasta seis comprobaciones: esquema, límites, citas, existencia y acceso abierto de las fuentes, y fidelidad, que juzga un evaluador aparte. Si una falla, el agente lo intenta una vez más; si sigue fallando, sale "Con advertencias" con los motivos. El estudiante decide y su decisión queda registrada. |
| 2:10 | Abra la **Revisión de estructura** de la Introducción | Hallazgos por severidad, con ubicación, qué revisar y el criterio de la guía desplegable. No reescribe. |
| 2:30 | Abra la **Revisión metodológica** | Detecta que el borrador afirma causalidad con un diseño correlacional y pregunta lo que falta en lugar de inventarlo. |
| 2:50 | Abra la **Propuesta de redacción** | Original y propuesta lado a lado: tachado lo que cambia, subrayado lo nuevo, cada cambio con su porqué. No agrega datos ni citas y no toca el borrador. |
| 3:10 | **Verificar las referencias de su borrador** y **Verificar las referencias** (unos 30 s) | Cada referencia se comprueba en Crossref y OpenAlex, sin modelo. [4] tiene el año equivocado, [5] no se localiza (está inventada), [6] usa el DOI de otra obra, [7] no se cita y el texto cita [8], que no está en la lista. Si un servicio cae, queda "no comprobable", nunca "inexistente". |
| 3:50 | **Buscar evidencia**: *Los detectores de texto generado por IA discriminan a los estudiantes que escriben en inglés como segunda lengua* (unos 30 s) | El corpus del tema no lo cubre: el sistema se abstiene ("Sin evidencia suficiente") en lugar de inventar. |
| 4:20 | **Aportar una fuente**: título *GPT detectors are biased against non-native English writers*, autores *Liang* y *Zou*, año *2023*, DOI *10.1016/j.patter.2023.100779*, y **Aportar la fuente** | Comprueba que la obra existe, propone la cita en la norma del caso y la guarda solo en la colección personal de este estudiante. Luego vuelve a buscar con su fuente (esa búsqueda tarda unos minutos: no hace falta esperarla). |
| 4:45 | Panel → **Ver su historial completo** y **Descargar el resumen** | La trayectoria completa del estudiante, filtrable por hito y fecha, y un resumen para su declaración de uso de herramientas de IA. |

## Qué decir si preguntan

- **¿Escribe el artículo?** No. Revisa, pregunta y sugiere con fuentes; la redacción y las decisiones son del estudiante, y quedan registradas.
- **¿Puede inventar referencias?** Ningún modelo escribe referencias: salen de Crossref, OpenAlex y doi.org. Las que el estudiante escribe se verifican, y una caída del servicio no se informa como "inexistente".
- **¿De dónde salen las fuentes?** Del corpus del tema (referencias de acceso abierto del artículo O1) y de las que el propio estudiante aporta.
- **¿Qué falta?** Ver `docs/demo/limitaciones.md`.
