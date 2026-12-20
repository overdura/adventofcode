# Advent of Code 2015 - Recap

[Español](#español) · [English](#english)

## Español

Una línea por día: tipo de problema y técnica clave.

| Día | Tipo de problema | Técnica clave | Lección de criterio |
|---|---|---|---|
| 1 | Recorrer una secuencia | Contador acumulado | Decidir qué hacer con lo inesperado (ignorar y avisar) |
| 2 | Parseo + fórmula por línea | Acumular resultados por línea | Distinguir lo que te dan (dimensiones) de lo que calculas (papel) |
| 3 | Simulación en cuadrícula infinita | Diccionario de coordenadas `(x, y)` | Tests en verde no demuestran que sea correcto (parche del (0,0)) |
| 4 | Búsqueda sin atajo | Fuerza bruta con límite de seguridad | Probar los límites exactos (609042 / 609043) |
| 5 | Validación de cadenas | Una función por regla | Contar posiciones en los casos frontera (`aaa` frente a `aaaa`) |
| 6 | Cuadrícula fija con operaciones por rangos | Matriz + tabla de reglas | Verificar asunciones en los datos, no suponerlas |
| 7 | Dependencias desordenadas | Recursión con caché (memoización) | Cuidado con los valores por defecto mutables (`cache={}`) |
| 8 | Escapes en cadenas literales | Recorrer de izquierda a derecha con índice manual | El orden de procesado importa (`"\\x27"` ocupa 4, no 1) |
| 9 | Ruta más corta/larga visitando todos los lugares | Permutaciones (fuerza bruta, viable con pocos lugares) | N lugares = N − 1 tramos (el problema de la valla) |
| 10 | Secuencia que se genera a sí misma (mira y di) | Agrupar iguales consecutivos; construir con lista + `join` | No perder el último grupo; el crecimiento exponencial cambia el coste |
| 11 | Buscar el siguiente valor válido | Incremento con acarreo (cuentakilómetros) + saltar bloques imposibles | Una regla se comprueba, no se genera; asunciones que dependen de una lista (`chr(ord("z") + 1)`) |
| 12 | Recorrer un documento JSON | Primero regex; después recursión sobre listas y diccionarios | Cambiar de solución cuando cambian los requisitos; un test puede documentar un límite conocido |
| 13 | Mesa redonda (orden circular) maximizando valores | Permutaciones + cerrar el círculo con `order[1:] + order[:1]` | Círculo: N personas = N pares (no N − 1); copiar con `dict(...)` para no modificar los datos originales |
| 14 | Simulación en el tiempo (carrera por segundos) | Simulación con estado por segundo + generador (`yield`); fórmula de ciclos como comprobación | Probar los momentos de cambio de estado; elegir la solución flexible cuando el coste es bajo |
| 15 | Repartir una cantidad fija entre varios elementos | Generar todos los repartos (recursión + `yield`) y filtrar | Leer bien la fórmula (multiplicar, no sumar); un ejemplo puede no distinguir dos interpretaciones |
| 16 | Encontrar el registro que encaja con unos datos | Filtro con regla como parámetro; comprobar que sale exactamente uno | Desconocido no es cero; cuando un test falla, preguntarse si se equivoca el test o el código |
| 17 | Qué subconjuntos suman una cantidad exacta | Combinaciones (`itertools.combinations`, trabaja por posición) | "Llenar todos" ≠ "usar todos": comprobar la interpretación con el ejemplo |
| 18 | Juego de la Vida en una cuadrícula | Construir una cuadrícula nueva en cada paso (actualización simultánea) | `grid[-1]` no da error en Python, es la última fila; copiar listas anidadas fila a fila |
| 19 | Reemplazos en cadenas: una vez (parte 1) y encadenados (parte 2) | Parte 1: `set` de resultados. Parte 2: ir hacia atrás con reintentos aleatorios | Un reemplazo ≠ reemplazar todo; con azar, verificar con semillas y un método independiente |
| 20 | Repartos en múltiplos (casas y elfos) | Criba: cada elfo suma en todas sus casas; límite superior para no ir al infinito | Buscar la PRIMERA implica recorrer en orden; "50 casas" eran 50 visitas por elfo |
| 21 | Combate por turnos + elegir equipo | Fuerza bruta sobre todas las compras válidas + simulación del combate | Escribir cada regla con su cuantificador (exactamente 1, opcional, como mucho 2); comprobar tras cada ataque |
| 22 | Combate por turnos eligiendo acción cada turno | Búsqueda con cola de prioridad (menor coste primero, idea de Dijkstra) | Las victorias también hacen cola; leer "player turn" según cómo usa el resto del texto esa palabra |
| 23 | Ejecutar un programa con saltos | Intérprete con contador de programa | Índice negativo en Python no da error (otra vez, como el día 18); "no negativo" incluye el 0 |
| 24 | Repartir en grupos de igual peso | Combinaciones de menor a mayor tamaño + comprobar que el resto se puede repartir | Orden de las reglas (menos paquetes y, si empatan, menor producto); filtrar por valor borra todos los repetidos |
| 25 | Posición en una tabla que se rellena por diagonales | Fórmula del turno + exponenciación modular (`pow` con tres argumentos) | No hace falta guardar la tabla: cada código solo depende del anterior |

## English

One line per day: problem type and key technique.

| Day | Problem type | Key technique | Judgment lesson |
|---|---|---|---|
| 1 | Walk through a sequence | Running counter | Decide what to do with unexpected input (ignore and warn) |
| 2 | Parsing + a formula per line | Add up results line by line | Tell apart what you are given (dimensions) from what you compute (paper) |
| 3 | Simulation on an infinite grid | Dictionary of `(x, y)` coordinates | Green tests don't prove it is correct (the (0,0) patch) |
| 4 | Search with no shortcut | Brute force with a safety limit | Test the exact limits (609042 / 609043) |
| 5 | String validation | One function per rule | Count positions in edge cases (`aaa` vs `aaaa`) |
| 6 | Fixed grid with range operations | Matrix + table of rules | Check assumptions in the data, don't guess them |
| 7 | Dependencies out of order | Recursion with a cache (memoization) | Beware of mutable default values (`cache={}`) |
| 8 | Escapes in string literals | Left-to-right scan with a manual index | Processing order matters (`"\\x27"` takes 4 characters, not 1) |
| 9 | Shortest/longest route visiting every place | Permutations (brute force, fine with few places) | N places = N − 1 legs (the fencepost problem) |
| 10 | Self-generating sequence (look-and-say) | Group equal neighbours; build with a list + `join` | Don't lose the last group; exponential growth changes the cost |
| 11 | Find the next valid value | Increment with carry (odometer) + skip impossible blocks | A rule is checked, not generated; assumptions that depend on a list (`chr(ord("z") + 1)`) |
| 12 | Walk a JSON document | First a regex; then recursion over lists and dicts | Change the solution when the requirements change; a test can document a known limit |
| 13 | Round table (circular order) maximizing values | Permutations + close the circle with `order[1:] + order[:1]` | Circle: N people = N pairs (not N − 1); copy with `dict(...)` so the original data is not changed |
| 14 | Simulation over time (race by seconds) | Per-second simulation with state + generator (`yield`); cycle formula as a cross-check | Test the moments when the state changes; choose the flexible solution when it is cheap |
| 15 | Split a fixed amount among several items | Generate every split (recursion + `yield`) and filter | Read the formula carefully (multiply, not add); an example may not tell two readings apart |
| 16 | Find the record that matches some data | Filter with the rule as a parameter; check that exactly one matches | Unknown is not zero; when a test fails, ask whether the test or the code is wrong |
| 17 | Which subsets add up to an exact amount | Combinations (`itertools.combinations` works by position) | "Fill all" ≠ "use all": check the reading against the example |
| 18 | Game of Life on a grid | Build a new grid every step (simultaneous update) | `grid[-1]` is not an error in Python, it is the last row; copy nested lists row by row |
| 19 | String replacements: once (part 1) and chained (part 2) | Part 1: a `set` of results. Part 2: work backwards with random retries | One replacement ≠ replace all; with randomness, verify with seeds and an independent method |
| 20 | Deliveries on multiples (houses and elves) | Sieve: each elf adds to all its houses; an upper bound instead of infinity | Finding the FIRST means scanning in order; "50 houses" meant 50 visits per elf |
| 21 | Turn-based fight + choosing equipment | Brute force over every valid purchase + fight simulation | Write each rule with its quantifier (exactly 1, optional, at most 2); check after every attack |
| 22 | Turn-based fight choosing an action every turn | Priority-queue search (cheapest first, the idea behind Dijkstra) | Wins must queue too; read "player turn" by how the rest of the text uses that word |
| 23 | Run a program with jumps | Interpreter with a program counter | A negative index is not an error in Python (again, like day 18); "non-negative" includes 0 |
| 24 | Split into groups of equal weight | Combinations from smallest to largest size + check the rest can be split | Order of the rules (fewest packages, then smallest product on a tie); filtering by value removes every duplicate |
| 25 | Position in a table filled by diagonals | Turn formula + modular exponentiation (`pow` with three arguments) | No need to store the table: each code only depends on the previous one |
