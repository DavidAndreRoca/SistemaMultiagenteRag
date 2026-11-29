# Limitaciones conocidas del prototipo

Para decirlas con honestidad en la presentación. Estado al 28 de noviembre de 2026.

1. **Es lento con el modelo gratuito.** Usamos Groq gratuito, que admite pocos tokens por minuto. Una revisión tarda de 1 a 4 minutos, y a veces el sistema espera y reintenta. Con un proveedor de pago bajaría a segundos; esa decisión tiene costo y está pendiente.
2. **Las guías del programa son provisionales.** Las redactamos nosotros a partir del catálogo de hitos; falta reemplazarlas por las guías oficiales del curso. Las revisiones de estructura, metodología, redacción y plan dependen de ellas.
3. **Los datos y los conjuntos de prueba no tienen revisión humana completa.** El borrador de demostración, las cuentas y varios conjuntos de prueba los generamos nosotros. Son ficticios.
4. **La recuperación no está calibrada.** Usamos los parámetros iniciales: precisión contextual de alrededor de 0,65 a 0,73 en nuestras pruebas, por debajo del 0,80 que pide la tesis. La calibración quedó pospuesta.
5. **El corpus es pequeño.** Hay 102 documentos de acceso abierto en dos temas. Muchas preguntas no tienen evidencia y el sistema se abstiene: es lo correcto, pero se nota.
6. **El evaluador de fidelidad usa el mismo modelo que los agentes.** La tesis permite un modelo distinto; aún no está elegido.
7. **No hay trazas en la nube (LangSmith).** Las pospusimos; el seguimiento usa registros propios del sistema.
8. **Faltan funciones del investigador:** configuración versionada y congelamiento, monitoreo de costos, exportación de métricas, eliminación de datos al cierre y despliegue en el servidor. Están planificadas para las fases siguientes.
9. **Corre en una laptop.** Se probó en Windows con Docker Desktop; aún no está desplegado en el servidor de la universidad.
10. **La importación del artículo O1 y la carga de PDF del corpus** funcionan, pero no se muestran en el recorrido de cinco minutos.
