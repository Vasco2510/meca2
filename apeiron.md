1. Dirty Read (Lectura sucia)

También llamado:

dependencia no confirmada
Qué implica

Una transacción lee datos que otra transacción modificó pero todavía NO confirmó (COMMIT).

Si la otra hace ROLLBACK, entonces la primera leyó información que nunca debió existir.

Ejemplo
Estado inicial
saldo = 100
Transacción T1
UPDATE cuenta SET saldo = 500;

Pero aún NO hace commit.

Transacción T2
SELECT saldo FROM cuenta;

Lee:

500
Luego T1 falla
ROLLBACK;

El saldo vuelve a:

100
Problema

T2 tomó decisiones usando un valor falso.

Caso borde importante

Imagina:

T2 aprueba un préstamo
basado en saldo = 500
pero ese dinero nunca existió realmente

Entonces el error ya contaminó otros procesos.

Idea clave

Se leyó un estado temporal que nunca fue válido definitivamente.

2. Non-Repeatable Read (Lectura no repetible)
Qué implica

Una transacción lee el mismo dato dos veces y obtiene valores distintos porque otra transacción lo modificó entre ambas lecturas.

Ejemplo
T1
SELECT saldo FROM cuenta;

Resultado:

100
T2
UPDATE cuenta SET saldo = 300;
COMMIT;
T1 vuelve a leer
SELECT saldo FROM cuenta;

Ahora obtiene:

300
Problema

La misma consulta dentro de la misma transacción dio resultados distintos.

Caso borde importante

Imagina:

T1 calcula:

promedio = (lectura1 + lectura2)/2

pero ambas lecturas corresponden a estados diferentes del sistema.

Entonces el cálculo mezcla tiempos distintos.

Idea clave

El dato cambió mientras la transacción seguía trabajando.

3. Phantom Read (Lectura fantasma)
Qué implica

La transacción repite una consulta por condición y aparecen o desaparecen filas nuevas.

Aquí NO cambia una fila existente.

Cambian los registros que cumplen la condición.

Ejemplo
T1
SELECT * FROM empleados
WHERE salario > 5000;

Obtiene:

10 filas
T2
INSERT INTO empleados VALUES (... salario=7000);
COMMIT;
T1 repite consulta

Ahora obtiene:

11 filas

Apareció un “fantasma”.

Diferencia con non-repeatable read
Non-repeatable read

Cambia:

una fila existente
Phantom read

Cambia:

el conjunto de filas
Caso borde importante

Imagina:

T1 verifica:

“no existen reservas para este asiento”

Luego T2 inserta una reserva.

T1 continúa creyendo que el asiento sigue libre.

Idea clave

Cambió el conjunto de resultados de una condición.

4. Lost Update (Actualización perdida)
Qué implica

Dos transacciones modifican el mismo dato y una sobrescribe el trabajo de la otra.

Ejemplo
Estado inicial
stock = 10
T1 lee
10
T2 lee
10
T1 resta 2
8

y hace commit.

T2 resta 3 usando valor viejo
7

y hace commit.

Resultado final
7

Pero debería ser:

5
Problema

Una actualización destruyó la otra.

Caso borde importante

Sucede muchísimo en:

ecommerce
inventarios
banca
contadores

porque múltiples usuarios modifican el mismo recurso simultáneamente.

Idea clave

Una escritura pisa otra sin considerar cambios intermedios.

5. Inconsistent Read / Incorrect Summary

También llamado:

lectura inconsistente
Qué implica

Una transacción lee datos parcialmente actualizados mientras otra operación grande está en progreso.

Ejemplo

Transferencia bancaria:

T1
Cuenta A: -100
Cuenta B: +100

Pero entre ambas operaciones:

T2 consulta total dinero.

Lee:

A ya reducido
B aún no aumentado

Entonces parece que desapareció dinero.

Caso borde importante

Muy peligroso en:

sistemas financieros
contabilidad
agregaciones