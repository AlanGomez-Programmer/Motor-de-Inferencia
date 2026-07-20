# MOTOR DE INFERENCIA EN PYTHON

Este es un sistema experto funcional para diagnóstico de problemas técnicos en computadoras

## Componentes del sistema experto

Este sistema incluye 5 componentes importantes para un SE (Sistema Experto)

Estos componentes son: 

1. **Base de conocimientos:** Es un array con diccionarios donde se encuentran las reglas junto a sus códigos, descripciones, condiciones y el nivel de confianza para opción. Esta base sirve como estructura de conocimientos para el SE.

2. **Base de Hechos:** Es donde se almacena los datos de cada caso. Para este sistema, se utiliza un conjunto que se encuentra vacío para que se pueda almacenar los datos de cada caso temporalmente.

3. **Motor de inferencia:** Este SE tiene varios procesos para el motor de inferecia. Se aplicaron los siguientes procesos:
    
    - **Equiparación:** Es el proceso central del motor de inferencia (pattern matching) donde retorna las reglas cuyas condiciones están satisfechas por los hechos que el usuario ingreso. Se guarda en un array llamado "conflict set"

    - **Resolución de conflictos:** Es el proceso donde se ordenan los datos que estan el array "conflict set" con mayor confianza a menor confiaza y la cantidad de condiciones que tiene cada regla que satisfaga. 

    - **Inferir:** Es el proceso que permite al sistema llegar a conclusiones y ejecuta el ciclo de equiparación → resolución → ejecución. 
    Para la inferencia, en la primera versión proporcionada se tenia el encadenamiento hacia adelante, luego se agrego el encadenamiento hacia atras. 
        - **Encadenamiento hacia atras:** Este proceso parte de una meta (una regla, identificada por su id, descripción o conclusión) y verifica de forma recursiva si los síntomas que esa regla necesita ya están confirmados en la base de hechos. Si falta alguno, lo reporta como pendiente en lugar de simplemente repetir la conclusión. Esto sirve para **justificar** el diagnóstico entregado por el encadenamiento hacia adelante: no solo se dice cuál es la regla ganadora, sino que se demuestra, condición por condición, que sí cumple con lo necesario para ser válida.

4. **Interfaz de explicación:** Es el componente encargado de mostrarle al usuario el razonamiento detrás del diagnóstico, no solo el resultado. Se divide en dos partes:

    - **Trazabilidad del razonamiento:** Muestra qué síntomas activaron la regla ganadora (la de mayor confianza) y cuáles otras reglas quedaron descartadas por tener menor confianza, para que el usuario entienda por qué se eligió esa y no otra.

    - **Encadenamiento hacia atrás (verificación):** Usa las funciones `backward_chain` y `mostrar_backward_chaining` para confirmar explícitamente que la regla elegida cumple con todas sus condiciones, o para señalar cuáles le faltarían en caso de que no las cumpliera del todo.

5. **Interfaz de usuario:** Contiene el diccionario `PREGUNTAS`, que indica cada síntoma de la base de conocimientos a una pregunta, y la función `consultar()`, que recorre esas preguntas, guarda las respuestas afirmativas en la base de hechos y finalmente llama a `inferir()` para ejecutar todo el ciclo del motor.

## Justificación de los ajustes realizados

* **Separación de la validación de entrada en `utils.py` (`recibirLetras`):** En la versión original, si el usuario ingresaba algo distinto de "s" o "n", ese texto se guardaba y nunca activaba ningún síntoma, sin avisarle al usuario que su respuesta no fue válida. Se agregó `recibirLetras()` para que valide la respuesta en un bucle y le vuelva a preguntar al usuario hasta que ingrese "s" o "n", mostrando el error en rojo (`ROJO`/`RESET`) para que sea más visible en consola. Esto evita que una respuesta mal escrita se interprete silenciosamente como "no".

* **Ampliación de la base de conocimientos (reglas R08, R09 y R10):** Se agregaron tres reglas nuevas para cubrir escenarios que no estaban contemplados: problemas de BIOS/UEFI, posible daño físico en la placa madre y fallas de hardware de audio. Cada una sigue el mismo formato que las reglas originales (id, descripción, condiciones, conclusión, confianza), para que el motor de inferencia las procese sin necesidad de cambios adicionales.

* **Nuevas preguntas en `PREGUNTAS`:** Como consecuencia de las reglas R08, R09 y R10, se agregaron las preguntas correspondientes a sus nuevas condiciones (`cambios_bios_recientes`, `olor_quemado_placa`, `sin_audio`, `audio_no_detectado`), manteniendo la consistencia entre la base de conocimientos y las preguntas que se le hacen al usuario.

## Explicación y justificación de los desafíos implementados

* **Encadenamiento hacia atrás (`backward_chain`):** Se implementó como una función recursivak. Dado un diagnóstico (meta), determinar qué síntomas habría que confirmar para llegar a él. La función se apoya en `buscar_regla()` para encontrar la regla asociada a una meta (por id, descripción o conclusión), y en una función interna `resolver()` que recorre las condiciones de esa regla. 

* **Verificación del diagnóstico (`mostrar_backward_chaining`):**  El sistema no solo entrega una conclusión, sino que la sustenta: toma la regla ganadora del encadenamiento hacia adelante y usa `backward_chain` para confirmar, síntoma por síntoma, que en verdad se cumple. Si todo está en la base de hechos, se imprime la confirmación; si algo faltara, se lista explícitamente qué falta por confirmar, en vez de simplemente repetir el nombre del diagnóstico.

## 🤔 Reflexión (Preguntas)

1. ¿Cuál es la diferencia principal entre un sistema experto y un programa de software tradicional?
    
    - El sistema experto es mejor que un sistema de software tradicional ya que se pude almacenar varias reglas para tener una mejor respuesta. Ya que un SE pueda estar entrenado con varias reglas para tener un mejor uso.

2. ¿Por qué se dice que los sistemas expertos tienen conocimiento separado de su motor de razonamiento? ¿Cuál es la ventaja de esto?

    - Porque se necesita de una base de conocimientos para aplicar el motor de inferiencia ya que todo el conocimeinto o las reglas lo tiene la base de conocimientos. 
    Su Ventaja es que el un motor puede usarse en multiples ocaciones con la misma lógica, sin importar si se necesita para reparación de computadoras o para detectar alguna enfermedad, etc.

3. ¿Qué es la base de hechos y en qué se diferencia de la base de conocimiento?

    - La diferecia esta en que la base de conocimientos es donde se almacenan las reglas del negocio mientras la base de hechos almacena los datos de cada caso. En pocas palabras se puede decir que la base de conocimientos se queda guardada para realizar las comparaciones, minetras las base de hechos puede ser guardada temporalmente.

4. ¿Qué significa que un sistema experto pueda "explicar su razonamiento"? ¿Por qué esto es importante en medicina o derecho?

    - Significa que el sistema no solo responde con una conclusión sin sentido, sino que un sistema experto puede mostrar e indicar los hechos que lo llevaron a esa respuesta, ya que los casos pasan por el motor de inferencia y sus encadenamientos da la mejor respuesta junto a su descripción del porque.
    - En derecho y en medicina es importante ya que una desición sin justificación no es válida y no es creible para los usuarios. Por lo tanto, un SE (sistema experto) debe de explicar su razonamiento.

5. ¿Por qué fracasaron comercialmente los sistemas expertos en los años 90? Menciona al menos 3 razones.

    1. Costo de mantenimiento: A medida que crece el número de relgas, se volvía dificil detectar contradicciones entre ellas. 
    2. Mucho tiempo: Al necesitar de un ser humano experto en el tema, se necesitaba demasiado tiempo para tener los conocimientos y realizar las reglas para el sistema. 
    3. Sistemas muy especificos: Los sistemas inteligentes funcionaban bien en un conocimiento en específico, por lo tanto algunas veces el SE podría fallar en algunos casos externos que no se tenian previstos.

6. Dada la siguiente regla: SI (fiebre AND tos) OR perdida_olfato ENTONCES sospecha_covid y los hechos: {fiebre=True, tos=False, perdida_olfato=True} — ¿Se activa la regla? ¿Por qué?

    - Sí, la regla se activa, porque aunque no se cumple (fiebre AND tos) el OR indica que si la peridida_olfato es True, activa la regla. Ya que el OR es un operador lógico que indica que no es necesario que se cumplan las dos opciones, con una que se cumpla es True (se activa la regla).

7. Completa la tabla de verdad para la expresión (A AND NOT B) OR (NOT A AND B) para todos los valores posibles de A y B.


    |A|B|NOT A|NOT B| A AND NOT B|NOT A AND B| (A AND NOT B) OR (NOT A AND B)
    | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
    V|V|F|F|F|F|F
    V|F|F|V|V|F|V
    F|V|V|F|F|V|V
    F|F|V|V|F|F|F

8. ¿Cuál es la diferencia entre encadenamiento hacia adelante y hacia atrás? Da un ejemplo de una situación real donde usarías cada uno.

    - La diferencia entre el encadenamiento hacia delante y hacia atrás es que, el encadenamiento hacia adelante aplica las reglas hasta que no se puedan derivar ningun hecho nuevo (muestra todas las conclusiones), mientras el encadenamiento hacia atrás, trabaja hacia atrás, buscando en la base de conocimientos las reglas que se podrían demostrar, verificando todas las condicioens la meta es verdadera. 

        ejemplo Encadenamiento hacia adelante:

        1. Un técnico de telefonos observa todos los sintomas visibles (la pantalla esta en negro, se escuchan sonido de notificaciones) y a partir de ahi puede deducir qué podría estar fallando.

        ejemplo Encadenameinto hacia atrás:

        1. Un médico sospecha de una enfermedad en específica (por experiencia o por un sínttoma que llama la atención) y pide exámenes para confirmar o descartar la hipótesis, en vez de manda todos los exámenes. 

9. Diseña 3 reglas IF-THEN para un sistema experto que asesore a estudiantes sobre qué lenguaje de programación aprender primero, basándose en su objetivo (desarrollo web, análisis de datos, desarrollo de videojuegos).

        R1: SI objetivo = "desarrollo_web" ENTONCES recomendar "JavaScript"
        R2: SI objetivo = "analisis_de_datos" ENTONCES recomendar "Python"
        R3: SI objetivo = "desarrollo_videojuegos" ENTONCES recomendar "C#" 

10. Dibuja la red de inferencia correspondiente a las 3 reglas que diseñaste en la pregunta anterior.

    ![redInferencia](./img/redInferencia.png)

11. ¿Qué problema de diseño podría surgir si dos reglas tienen exactamente las mismas condiciones pero conclusiones diferentes? ¿Cómo lo resolverías?

    1. El problema que puede surgir a causa de tener las mismas condiciones, es que no puede haber una diferenciación entre las reglas, la cuál puede generar inconsistencias y confundir al sistema en cual debería de elegir. Por lo tanto no es lo más recomendable.
    2. Para tener un mejor diseño y una mejor estrucutra. La mejor opción es investigar si la regla tiene otra caracteristica para tener una mejor diferenciación para cada regla y así poder tener una mejor conclusión.
