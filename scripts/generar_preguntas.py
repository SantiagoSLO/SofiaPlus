"""
Script para generar preguntas de prueba para el sistema de evaluación.
Crea categorías si no existen y genera 50 preguntas por cada categoría.
"""
import os
import sys
import django
import random
import io

# Configurar salida UTF-8 para Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Agregar el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')
django.setup()

from evaluaciones.models import Categoria, Pregunta, OpcionRespuesta, TipoExamen

# Definición de categorías y sus preguntas
CATEGORIAS_DATA = [
    {
        'nombre': 'Python',
        'descripcion': 'Preguntas sobre el lenguaje de programación Python',
        'icono': 'fab fa-python',
        'color': '#3776ab',
        'preguntas': [
            {'texto': '¿Cuál es la función correcta para imprimir en Python?', 'opciones': [('print()', True), ('echo()', False), ('console.log()', False), ('display()', False)], 'explicacion': 'print() es la función incorporada en Python para imprimir en consola.'},
            {'texto': '¿Qué tipo de dato es: mi_lista = [1, 2, 3]?', 'opciones': [('Lista', True), ('Tupla', False), ('Diccionario', False), ('Conjunto', False)], 'explicacion': 'Los corchetes [] definen una lista en Python.'},
            {'texto': '¿Cuál es la forma correcta de crear un diccionario en Python?', 'opciones': [('mi_dict = {}', True), ('mi_dict = []', False), ('mi_dict = ()', False), ('mi_dict = set()', False)], 'explicacion': 'Las llaves {} se usan para crear diccionarios.'},
            {'texto': '¿Qué método se usa para agregar un elemento al final de una lista?', 'opciones': [('append()', True), ('add()', False), ('insert()', False), ('push()', False)], 'explicacion': 'append() agrega un elemento al final de la lista.'},
            {'texto': '¿Cuál es el resultado de: len("Hola")?', 'opciones': [('4', True), ('5', False), ('Error', False), ('"Hola"', False)], 'explicacion': 'len() devuelve la longitud de la cadena, que es 4 caracteres.'},
            {'texto': '¿Qué palabra clave se usa para definir una función en Python?', 'opciones': [('def', True), ('function', False), ('func', False), ('define', False)], 'explicacion': 'def es la palabra clave para definir funciones en Python.'},
            {'texto': '¿Cuál es el operador de exponenciación en Python?', 'opciones': [('**', True), ('^', False), ('exp()', False), ('//', False)], 'explicacion': 'El operador ** se usa para exponenciación en Python.'},
            {'texto': '¿Qué devuelve: type(3.14)?', 'opciones': [('<class \'float\'>', True), ('<class \'int\'>', False), ('<class \'str\'>', False), ('<class \'number\'>', False)], 'explicacion': '3.14 es un número de punto flotante.'},
            {'texto': '¿Cuál es la forma correcta de comentar una línea en Python?', 'opciones': [('# comentario', True), ('// comentario', False), ('/* comentario */', False), ('-- comentario', False)], 'explicacion': 'El símbolo # se usa para comentarios de una línea en Python.'},
            {'texto': '¿Qué método convierte una cadena a mayúsculas?', 'opciones': [('upper()', True), ('uppercase()', False), ('toUpperCase()', False), ('mayus()', False)], 'explicacion': 'upper() convierte todos los caracteres a mayúsculas.'},
            {'texto': '¿Cuál es el resultado de: 10 // 3?', 'opciones': [('3', True), ('3.33', False), ('1', False), ('Error', False)], 'explicacion': '// es el operador de división entera, que trunca el resultado.'},
            {'texto': '¿Qué estructura se usa para manejar excepciones en Python?', 'opciones': [('try/except', True), ('try/catch', False), ('if/else', False), ('do/while', False)], 'explicacion': 'Python usa try/except para manejo de excepciones.'},
            {'texto': '¿Cuál es la forma correcta de importar un módulo completo?', 'opciones': [('import modulo', True), ('using modulo', False), ('require modulo', False), ('include modulo', False)], 'explicacion': 'import modulo importa todo el módulo.'},
            {'texto': '¿Qué devuelve: bool(0)?', 'opciones': [('False', True), ('True', False), ('0', False), ('Error', False)], 'explicacion': '0 se evalúa como False en un contexto booleano.'},
            {'texto': '¿Cuál es el método para eliminar un elemento por índice en una lista?', 'opciones': [('pop()', True), ('remove()', False), ('delete()', False), ('del()', False)], 'explicacion': 'pop() elimina y devuelve el elemento en el índice especificado.'},
            {'texto': '¿Qué es una tupla en Python?', 'opciones': [('Una secuencia inmutable', True), ('Una secuencia mutable', False), ('Un tipo de función', False), ('Un operador', False)], 'explicacion': 'Las tuplas son secuencias inmutables de elementos.'},
            {'texto': '¿Cuál es el resultado de: "Python"[0]?', 'opciones': [('P', True), ('ython', False), ('Error', False), ('0', False)], 'explicacion': 'Los índices comienzan en 0, por lo que [0] devuelve el primer carácter.'},
            {'texto': '¿Qué método se usa para unir elementos de una lista en una cadena?', 'opciones': [('join()', True), ('concat()', False), ('merge()', False), ('combine()', False)], 'explicacion': 'join() une los elementos de un iterable en una cadena.'},
            {'texto': '¿Cuál es la forma correcta de crear un conjunto en Python?', 'opciones': [('set()', True), ('{}', False), ('[]', False), ('()', False)], 'explicacion': 'set() crea un conjunto vacío. {} crea un diccionario vacío.'},
            {'texto': '¿Qué devuelve: range(5)?', 'opciones': [('Un objeto range con valores 0-4', True), ('Una lista [0,1,2,3,4]', False), ('Un objeto range con valores 1-5', False), ('Error', False)], 'explicacion': 'range(5) genera valores de 0 a 4, no incluye el 5.'},
            {'texto': '¿Cuál es el método para obtener las claves de un diccionario?', 'opciones': [('keys()', True), ('getKeys()', False), ('keyList()', False), ('get_keys()', False)], 'explicacion': 'keys() devuelve una vista de las claves del diccionario.'},
            {'texto': '¿Qué palabra clave se usa para herencia en Python?', 'opciones': [('class Hijo(Padre):', True), ('class Hijo extends Padre:', False), ('class Hijo inherits Padre:', False), ('class Hijo : Padre:', False)], 'explicacion': 'Python usa paréntesis para indicar herencia de clases.'},
            {'texto': '¿Cuál es el resultado de: 2 ** 3?', 'opciones': [('8', True), ('6', False), ('5', False), ('9', False)], 'explicacion': '2 ** 3 = 2 elevado a la 3 = 8.'},
            {'texto': '¿Qué método se usa para ordenar una lista?', 'opciones': [('sort()', True), ('order()', False), ('arrange()', False), ('sorted()', False)], 'explicacion': 'sort() ordena la lista in-place. sorted() devuelve una nueva lista.'},
            {'texto': '¿Cuál es la forma correcta de definir una lambda?', 'opciones': [('lambda x: x * 2', True), ('function(x) => x * 2', False), ('def lambda x: x * 2', False), ('x => x * 2', False)], 'explicacion': 'Las lambdas en Python se definen con la palabra clave lambda.'},
            {'texto': '¿Qué es un decorador en Python?', 'opciones': [('Una función que modifica otra función', True), ('Un tipo de comentario', False), ('Un operador especial', False), ('Una estructura de control', False)], 'explicacion': 'Los decoradores son funciones que modifican el comportamiento de otras funciones.'},
            {'texto': '¿Cuál es el resultado de: "hello".capitalize()?', 'opciones': [('Hello', True), ('HELLO', False), ('hello', False), ('Error', False)], 'explicacion': 'capitalize() pone la primera letra en mayúscula.'},
            {'texto': '¿Qué método se usa para encontrar el índice de un elemento en una lista?', 'opciones': [('index()', True), ('find()', False), ('search()', False), ('position()', False)], 'explicacion': 'index() devuelve el índice del primer elemento coincidente.'},
            {'texto': '¿Cuál es la forma correcta de abrir un archivo para lectura?', 'opciones': [('open("archivo.txt", "r")', True), ('open("archivo.txt", "read")', False), ('read("archivo.txt")', False), ('file.open("archivo.txt")', False)], 'explicacion': 'open() con modo "r" abre el archivo para lectura.'},
            {'texto': '¿Qué devuelve: isinstance(5, int)?', 'opciones': [('True', True), ('False', False), ('5', False), ('int', False)], 'explicacion': 'isinstance() verifica si un objeto es instancia de una clase.'},
            {'texto': '¿Cuál es el método para dividir una cadena por un separador?', 'opciones': [('split()', True), ('divide()', False), ('separate()', False), ('cut()', False)], 'explicacion': 'split() divide una cadena en una lista usando un separador.'},
            {'texto': '¿Qué es un generador en Python?', 'opciones': [('Una función que usa yield', True), ('Una función que usa return', False), ('Un tipo de bucle', False), ('Un tipo de dato', False)], 'explicacion': 'Los generadores usan yield para producir valores de forma lazy.'},
            {'texto': '¿Cuál es el resultado de: list(range(3))?', 'opciones': [('[0, 1, 2]', True), ('[1, 2, 3]', False), ('[0, 1, 2, 3]', False), ('(0, 1, 2)', False)], 'explicacion': 'list(range(3)) crea una lista con los valores 0, 1, 2.'},
            {'texto': '¿Qué método se usa para eliminar espacios en blanco al inicio y final de una cadena?', 'opciones': [('strip()', True), ('trim()', False), ('clean()', False), ('remove_spaces()', False)], 'explicacion': 'strip() elimina espacios en blanco al inicio y final.'},
            {'texto': '¿Cuál es la forma correcta de crear una lista por comprensión?', 'opciones': [('[x for x in range(10)]', True), ('for x in range(10): [x]', False), ('list(for x in range(10): x)', False), ('{x for x in range(10)}', False)], 'explicacion': 'Las listas por comprensión usan [expresión for item in iterable].'},
            {'texto': '¿Qué devuelve: "abc".find("b")?', 'opciones': [('1', True), ('2', False), ('True', False), ('"b"', False)], 'explicacion': 'find() devuelve el índice de la primera ocurrencia, o -1 si no encuentra.'},
            {'texto': '¿Cuál es el método para copiar una lista?', 'opciones': [('copy()', True), ('clone()', False), ('duplicate()', False), ('replicate()', False)], 'explicacion': 'copy() crea una copia superficial de la lista.'},
            {'texto': '¿Qué es el GIL en Python?', 'opciones': [('Global Interpreter Lock', True), ('General Input Loop', False), ('Graphical Interface Layer', False), ('Generic Import Library', False)], 'explicacion': 'GIL es el Global Interpreter Lock que afecta el multithreading.'},
            {'texto': '¿Cuál es el resultado de: 3 % 2?', 'opciones': [('1', True), ('0', False), ('1.5', False), ('Error', False)], 'explicacion': '% es el operador módulo, devuelve el resto de la división.'},
            {'texto': '¿Qué método se usa para verificar si una cadena empieza con cierto texto?', 'opciones': [('startswith()', True), ('beginswith()', False), ('starts()', False), ('hasprefix()', False)], 'explicacion': 'startswith() verifica si una cadena comienza con el prefijo dado.'},
            {'texto': '¿Cuál es la forma correcta de definir un método estático?', 'opciones': [('@staticmethod', True), ('@static', False), ('static def', False), ('@classmethod', False)], 'explicacion': '@staticmethod es el decorador para métodos estáticos.'},
            {'texto': '¿Qué devuelve: any([False, False, True])?', 'opciones': [('True', True), ('False', False), ('[True]', False), ('Error', False)], 'explicacion': 'any() devuelve True si al menos un elemento es verdadero.'},
            {'texto': '¿Cuál es el método para obtener valores de un diccionario con valor por defecto?', 'opciones': [('get()', True), ('getValue()', False), ('fetch()', False), ('retrieve()', False)], 'explicacion': 'get() devuelve el valor o un valor por defecto si la clave no existe.'},
            {'texto': '¿Qué es un context manager en Python?', 'opciones': [('Un objeto que usa with', True), ('Un tipo de bucle', False), ('Una función especial', False), ('Un módulo del sistema', False)], 'explicacion': 'Los context managers se usan con la sentencia with.'},
            {'texto': '¿Cuál es el resultado de: max([1, 5, 3, 2])?', 'opciones': [('5', True), ('1', False), ('[1, 5, 3, 2]', False), ('Error', False)], 'explicacion': 'max() devuelve el valor máximo de un iterable.'},
            {'texto': '¿Qué método se usa para invertir una lista?', 'opciones': [('reverse()', True), ('invert()', False), ('flip()', False), ('backwards()', False)], 'explicacion': 'reverse() invierte la lista in-place.'},
            {'texto': '¿Cuál es la forma correcta de manejar múltiples excepciones?', 'opciones': [('except (TypeError, ValueError):', True), ('except TypeError, ValueError:', False), ('catch TypeError, ValueError:', False), ('except TypeError or ValueError:', False)], 'explicacion': 'Múltiples excepciones se manejan con paréntesis en la cláusula except.'},
            {'texto': '¿Qué devuelve: all([True, True, False])?', 'opciones': [('False', True), ('True', False), ('[True, True, False]', False), ('Error', False)], 'explicacion': 'all() devuelve True solo si todos los elementos son verdaderos.'},
        ]
    },
    {
        'nombre': 'JavaScript',
        'descripcion': 'Preguntas sobre el lenguaje de programación JavaScript',
        'icono': 'fab fa-js',
        'color': '#f7df1e',
        'preguntas': [
            {'texto': '¿Cuál es la forma correcta de declarar una variable en JavaScript moderno?', 'opciones': [('let y const', True), ('var', False), ('variable', False), ('dim', False)], 'explicacion': 'let y const son las formas modernas de declarar variables en ES6+.'},
            {'texto': '¿Qué devuelve: typeof null?', 'opciones': [('object', True), ('null', False), ('undefined', False), ('Error', False)], 'explicacion': 'typeof null devuelve "object", lo cual es un error histórico de JavaScript.'},
            {'texto': '¿Cuál es el resultado de: "5" + 3?', 'opciones': [('53', True), ('8', False), ('Error', False), ('undefined', False)], 'explicacion': 'JavaScript concatena cuando uno de los operandos es string.'},
            {'texto': '¿Qué método se usa para agregar un elemento al final de un array?', 'opciones': [('push()', True), ('append()', False), ('add()', False), ('insert()', False)], 'explicacion': 'push() agrega elementos al final de un array.'},
            {'texto': '¿Cuál es la diferencia entre == y ===?', 'opciones': [('=== compara valor y tipo', True), ('== compara valor y tipo', False), ('No hay diferencia', False), ('=== es más rápido', False)], 'explicacion': '=== es comparación estricta (valor y tipo), == solo compara valor.'},
            {'texto': '¿Qué devuelve: [] == false?', 'opciones': [('true', True), ('false', False), ('Error', False), ('undefined', False)], 'explicacion': 'Los arrays vacíos se coercionan a false en comparaciones con ==.'},
            {'texto': '¿Cuál es la forma correcta de crear una función flecha?', 'opciones': [('const fn = () => {}', True), ('function => fn() {}', False), ('fn() => {}', False), ('arrow fn() {}', False)], 'explicacion': 'Las funciones flecha usan la sintaxis () => {}.'},
            {'texto': '¿Qué método itera sobre cada elemento de un array?', 'opciones': [('forEach()', True), ('each()', False), ('loop()', False), ('iterate()', False)], 'explicacion': 'forEach() ejecuta una función por cada elemento del array.'},
            {'texto': '¿Cuál es el resultado de: [1, 2, 3].map(x => x * 2)?', 'opciones': [('[2, 4, 6]', True), ('[1, 2, 3]', False), ('6', False), ('Error', False)], 'explicacion': 'map() crea un nuevo array con los resultados de la función.'},
            {'texto': '¿Qué es el hoisting en JavaScript?', 'opciones': [('Elevar declaraciones al inicio del scope', True), ('Un tipo de bucle', False), ('Un método de arrays', False), ('Un operador', False)], 'explicacion': 'Hoisting mueve las declaraciones al inicio del contexto de ejecución.'},
            {'texto': '¿Cuál es la forma correcta de desestructurar un objeto?', 'opciones': [('const {name} = obj', True), ('const name = obj.name', False), ('const [name] = obj', False), ('obj.extract(name)', False)], 'explicacion': 'La desestructuración de objetos usa llaves {}.'},
            {'texto': '¿Qué devuelve: typeof undefined?', 'opciones': [('undefined', True), ('null', False), ('object', False), ('Error', False)], 'explicacion': 'typeof undefined devuelve "undefined".'},
            {'texto': '¿Cuál es el método para convertir un JSON string a objeto?', 'opciones': [('JSON.parse()', True), ('JSON.toString()', False), ('parseJSON()', False), ('JSON.decode()', False)], 'explicacion': 'JSON.parse() convierte una cadena JSON a objeto JavaScript.'},
            {'texto': '¿Qué es un Promise en JavaScript?', 'opciones': [('Un objeto para operaciones asíncronas', True), ('Una función callback', False), ('Un tipo de variable', False), ('Un operador', False)], 'explicacion': 'Promise representa un valor que puede estar disponible en el futuro.'},
            {'texto': '¿Cuál es el resultado de: 2 ** 3?', 'opciones': [('8', True), ('6', False), ('5', False), ('Error', False)], 'explicacion': '** es el operador de exponenciación en JavaScript.'},
            {'texto': '¿Qué método filtra elementos de un array?', 'opciones': [('filter()', True), ('where()', False), ('select()', False), ('find()', False)], 'explicacion': 'filter() crea un nuevo array con elementos que pasan la condición.'},
            {'texto': '¿Cuál es la forma correcta de usar async/await?', 'opciones': [('async function fn() { await promise; }', True), ('await function fn() { async promise; }', False), ('function async fn() { await promise; }', False), ('async() => { await promise; }', False)], 'explicacion': 'async declara una función asíncrona, await espera una Promise.'},
            {'texto': '¿Qué devuelve: [1, 2, 3].length?', 'opciones': [('3', True), ('2', False), ('[1, 2, 3]', False), ('undefined', False)], 'explicacion': 'length devuelve el número de elementos en el array.'},
            {'texto': '¿Cuál es el método para unir elementos de un array en un string?', 'opciones': [('join()', True), ('concat()', False), ('merge()', False), ('toString()', False)], 'explicacion': 'join() une todos los elementos en un string.'},
            {'texto': '¿Qué es el DOM?', 'opciones': [('Document Object Model', True), ('Data Object Model', False), ('Document Oriented Model', False), ('Digital Object Model', False)], 'explicacion': 'DOM es la representación del documento HTML como objetos.'},
            {'texto': '¿Cuál es la forma correcta de seleccionar un elemento por ID?', 'opciones': [('document.getElementById()', True), ('document.getElement()', False), ('document.selectById()', False), ('document.querySelector("#id")', False)], 'explicacion': 'getElementById() selecciona un elemento por su ID.'},
            {'texto': '¿Qué método elimina el último elemento de un array?', 'opciones': [('pop()', True), ('remove()', False), ('delete()', False), ('shift()', False)], 'explicacion': 'pop() elimina y devuelve el último elemento del array.'},
            {'texto': '¿Cuál es el resultado de: "hello".toUpperCase()?', 'opciones': [('HELLO', True), ('hello', False), ('Hello', False), ('Error', False)], 'explicacion': 'toUpperCase() convierte todos los caracteres a mayúsculas.'},
            {'texto': '¿Qué es un closure en JavaScript?', 'opciones': [('Una función que recuerda su scope', True), ('Un tipo de bucle', False), ('Un método de arrays', False), ('Un operador', False)], 'explicacion': 'Un closure es una función que tiene acceso a variables de su scope exterior.'},
            {'texto': '¿Cuál es el método para encontrar un elemento en un array?', 'opciones': [('find()', True), ('search()', False), ('locate()', False), ('get()', False)], 'explicacion': 'find() devuelve el primer elemento que cumple la condición.'},
            {'texto': '¿Qué devuelve: typeof []?', 'opciones': [('object', True), ('array', False), ('undefined', False), ('Error', False)], 'explicacion': 'Los arrays son objetos en JavaScript.'},
            {'texto': '¿Cuál es la forma correcta de crear un objeto?', 'opciones': [('const obj = {}', True), ('const obj = []', False), ('const obj = ()', False), ('object obj = {}', False)], 'explicacion': 'Los objetos se crean con llaves {}.'},
            {'texto': '¿Qué método verifica si un array incluye un elemento?', 'opciones': [('includes()', True), ('contains()', False), ('has()', False), ('indexOf()', False)], 'explicacion': 'includes() devuelve true si el array contiene el elemento.'},
            {'texto': '¿Cuál es el resultado de: Boolean("")?', 'opciones': [('false', True), ('true', False), ('""', False), ('Error', False)], 'explicacion': 'Una cadena vacía se evalúa como false.'},
            {'texto': '¿Qué es el event loop en JavaScript?', 'opciones': [('Un mecanismo para ejecutar código asíncrono', True), ('Un tipo de bucle', False), ('Un evento del DOM', False), ('Un método de arrays', False)], 'explicacion': 'El event loop maneja la ejecución de callbacks asíncronos.'},
            {'texto': '¿Cuál es el método para convertir a número?', 'opciones': [('Number()', True), ('toNumber()', False), ('parseInt() solo', False), ('convert()', False)], 'explicacion': 'Number() convierte un valor a número.'},
            {'texto': '¿Qué devuelve: Math.floor(4.9)?', 'opciones': [('4', True), ('5', False), ('4.9', False), ('Error', False)], 'explicacion': 'Math.floor() redondea hacia abajo.'},
            {'texto': '¿Cuál es la forma correcta de exportar un módulo ES6?', 'opciones': [('export default fn', True), ('module.exports = fn', False), ('exports.fn = fn', False), ('export fn default', False)], 'explicacion': 'export default es la sintaxis de ES6 para exportar.'},
            {'texto': '¿Qué método elimina el primer elemento de un array?', 'opciones': [('shift()', True), ('unshift()', False), ('pop()', False), ('remove()', False)], 'explicacion': 'shift() elimina el primer elemento del array.'},
            {'texto': '¿Cuál es el resultado de: [1, 2].concat([3, 4])?', 'opciones': [('[1, 2, 3, 4]', True), ('[[1, 2], [3, 4]]', False), ('[1, 2]', False), ('Error', False)], 'explicacion': 'concat() une dos o más arrays.'},
            {'texto': '¿Qué es NaN?', 'opciones': [('Not a Number', True), ('Null a Number', False), ('Not a Null', False), ('Number as Null', False)], 'explicacion': 'NaN significa Not a Number, resultado de operaciones inválidas.'},
            {'texto': '¿Cuál es el método para invertir un array?', 'opciones': [('reverse()', True), ('invert()', False), ('flip()', False), ('backwards()', False)], 'explicacion': 'reverse() invierte el orden de los elementos del array.'},
            {'texto': '¿Qué devuelve: typeof function() {}?', 'opciones': [('function', True), ('object', False), ('undefined', False), ('Error', False)], 'explicacion': 'typeof devuelve "function" para funciones.'},
            {'texto': '¿Cuál es la forma correcta de usar template literals?', 'opciones': [('`Hola ${nombre}`', True), ('"Hola " + nombre', False), ("'Hola ' + nombre", False), ('"Hola ${nombre}"', False)], 'explicacion': 'Template literals usan backticks y ${} para interpolación.'},
            {'texto': '¿Qué método reduce un array a un solo valor?', 'opciones': [('reduce()', True), ('sum()', False), ('aggregate()', False), ('combine()', False)], 'explicacion': 'reduce() aplica una función reductora a cada elemento.'},
            {'texto': '¿Cuál es el resultado de: 1 == "1"?', 'opciones': [('true', True), ('false', False), ('Error', False), ('undefined', False)], 'explicacion': '== realiza coerción de tipos, entonces 1 == "1" es true.'},
            {'texto': '¿Qué es el prototype en JavaScript?', 'opciones': [('Mecanismo de herencia', True), ('Un tipo de función', False), ('Un método de arrays', False), ('Un operador', False)], 'explicacion': 'prototype permite la herencia en JavaScript.'},
            {'texto': '¿Cuál es el método para ordenar un array?', 'opciones': [('sort()', True), ('order()', False), ('arrange()', False), ('sorted()', False)], 'explicacion': 'sort() ordena los elementos del array.'},
            {'texto': '¿Qué devuelve: isNaN("hello")?', 'opciones': [('true', True), ('false', False), ('"hello"', False), ('Error', False)], 'explicacion': 'isNaN() devuelve true porque "hello" no es un número.'},
            {'texto': '¿Cuál es la forma correcta de agregar un event listener?', 'opciones': [('addEventListener()', True), ('onEvent()', False), ('attachEvent()', False), ('listen()', False)], 'explicacion': 'addEventListener() registra un evento en un elemento.'},
            {'texto': '¿Qué método crea un nuevo array con elementos que pasan una prueba?', 'opciones': [('filter()', True), ('map()', False), ('find()', True), ('some()', False)], 'explicacion': 'filter() crea un nuevo array con elementos que cumplen la condición.'},
            {'texto': '¿Cuál es el resultado de: Object.keys({a: 1, b: 2})?', 'opciones': [('["a", "b"]', True), ('[1, 2]', False), ('{a: 1, b: 2}', False), ('Error', False)], 'explicacion': 'Object.keys() devuelve un array con las claves del objeto.'},
            {'texto': '¿Qué es this en JavaScript?', 'opciones': [('Referencia al contexto actual', True), ('Una variable global', False), ('Un operador', False), ('Un método', False)], 'explicacion': 'this se refiere al objeto que está ejecutando la función actual.'},
            {'texto': '¿Cuál es el método para convertir un objeto a JSON string?', 'opciones': [('JSON.stringify()', True), ('JSON.toString()', False), ('toJSON()', False), ('JSON.encode()', False)], 'explicacion': 'JSON.stringify() convierte un objeto a cadena JSON.'},
        ]
    },
    {
        'nombre': 'SQL',
        'descripcion': 'Preguntas sobre bases de datos SQL',
        'icono': 'fas fa-database',
        'color': '#336791',
        'preguntas': [
            {'texto': '¿Cuál es el comando para seleccionar todos los registros de una tabla?', 'opciones': [('SELECT * FROM tabla', True), ('GET ALL FROM tabla', False), ('SELECT ALL tabla', False), ('FROM tabla SELECT *', False)], 'explicacion': 'SELECT * selecciona todas las columnas de la tabla.'},
            {'texto': '¿Qué comando se usa para insertar un nuevo registro?', 'opciones': [('INSERT INTO', True), ('ADD INTO', False), ('CREATE INTO', False), ('PUT INTO', False)], 'explicacion': 'INSERT INTO se usa para insertar nuevos registros.'},
            {'texto': '¿Cuál es la cláusula para filtrar resultados?', 'opciones': [('WHERE', True), ('FILTER', False), ('WHEN', False), ('IF', False)], 'explicacion': 'WHERE filtra los resultados según una condición.'},
            {'texto': '¿Qué comando elimina registros de una tabla?', 'opciones': [('DELETE FROM', True), ('REMOVE FROM', False), ('DROP FROM', False), ('ERASE FROM', False)], 'explicacion': 'DELETE FROM elimina registros de una tabla.'},
            {'texto': '¿Cuál es el comando para crear una nueva tabla?', 'opciones': [('CREATE TABLE', True), ('NEW TABLE', False), ('ADD TABLE', False), ('MAKE TABLE', False)], 'explicacion': 'CREATE TABLE crea una nueva tabla en la base de datos.'},
            {'texto': '¿Qué cláusula se usa para ordenar resultados?', 'opciones': [('ORDER BY', True), ('SORT BY', False), ('ARRANGE BY', False), ('GROUP BY', False)], 'explicacion': 'ORDER BY ordena los resultados por una o más columnas.'},
            {'texto': '¿Cuál es el comando para modificar registros existentes?', 'opciones': [('UPDATE', True), ('MODIFY', False), ('CHANGE', False), ('ALTER', False)], 'explicacion': 'UPDATE modifica registros existentes en una tabla.'},
            {'texto': '¿Qué es una PRIMARY KEY?', 'opciones': [('Un identificador único para cada registro', True), ('Una clave foránea', False), ('Un índice', False), ('Una restricción de valor', False)], 'explicacion': 'PRIMARY KEY es un identificador único para cada fila.'},
            {'texto': '¿Cuál es el comando para eliminar una tabla completa?', 'opciones': [('DROP TABLE', True), ('DELETE TABLE', False), ('REMOVE TABLE', False), ('ERASE TABLE', False)], 'explicacion': 'DROP TABLE elimina la tabla completa con su estructura.'},
            {'texto': '¿Qué hace INNER JOIN?', 'opciones': [('Devuelve registros que coinciden en ambas tablas', True), ('Devuelve todos los registros de la tabla izquierda', False), ('Devuelve todos los registros de ambas tablas', False), ('Combina tablas sin condición', False)], 'explicacion': 'INNER JOIN devuelve solo los registros que tienen coincidencia en ambas tablas.'},
            {'texto': '¿Cuál es la función para contar registros?', 'opciones': [('COUNT()', True), ('SUM()', False), ('TOTAL()', False), ('NUMBER()', False)], 'explicacion': 'COUNT() cuenta el número de registros.'},
            {'texto': '¿Qué cláusula agrupa filas con valores iguales?', 'opciones': [('GROUP BY', True), ('ORDER BY', False), ('CLUSTER BY', False), ('PARTITION BY', False)], 'explicacion': 'GROUP BY agrupa filas que tienen los mismos valores.'},
            {'texto': '¿Cuál es el comando para agregar una columna a una tabla existente?', 'opciones': [('ALTER TABLE ADD COLUMN', True), ('UPDATE TABLE ADD', False), ('MODIFY TABLE ADD', False), ('INSERT COLUMN INTO', False)], 'explicacion': 'ALTER TABLE con ADD COLUMN agrega una nueva columna.'},
            {'texto': '¿Qué es una FOREIGN KEY?', 'opciones': [('Una referencia a la clave primaria de otra tabla', True), ('Una clave primaria', False), ('Un índice único', False), ('Una restricción de valor', False)], 'explicacion': 'FOREIGN KEY establece una relación entre dos tablas.'},
            {'texto': '¿Cuál es el resultado de: SELECT DISTINCT?', 'opciones': [('Valores únicos', True), ('Todos los valores', False), ('El primer valor', False), ('El último valor', False)], 'explicacion': 'DISTINCT elimina duplicados del resultado.'},
            {'texto': '¿Qué hace LEFT JOIN?', 'opciones': [('Devuelve todos los registros de la tabla izquierda', True), ('Devuelve solo coincidencias', False), ('Devuelve todos los de la derecha', False), ('Devuelve registros sin coincidencia', False)], 'explicacion': 'LEFT JOIN devuelve todos los registros de la tabla izquierda y las coincidencias de la derecha.'},
            {'texto': '¿Cuál es la función para obtener el valor máximo?', 'opciones': [('MAX()', True), ('HIGHEST()', False), ('TOP()', False), ('LARGEST()', False)], 'explicacion': 'MAX() devuelve el valor máximo de una columna.'},
            {'texto': '¿Qué es un INDEX en SQL?', 'opciones': [('Una estructura para acelerar búsquedas', True), ('Una clave primaria', False), ('Una tabla', False), ('Una restricción', False)], 'explicacion': 'INDEX mejora la velocidad de búsqueda en una tabla.'},
            {'texto': '¿Cuál es el operador para comparar con una lista de valores?', 'opciones': [('IN', True), ('CONTAINS', False), ('HAS', False), ('WITHIN', False)], 'explicacion': 'IN verifica si un valor está en una lista de valores.'},
            {'texto': '¿Qué hace HAVING?', 'opciones': [('Filtra grupos después de GROUP BY', True), ('Filtra filas individuales', False), ('Ordena resultados', False), ('Agrupa resultados', False)], 'explicacion': 'HAVING filtra grupos, se usa después de GROUP BY.'},
            {'texto': '¿Cuál es la función para calcular el promedio?', 'opciones': [('AVG()', True), ('MEAN()', False), ('AVERAGE()', False), ('PROM()', False)], 'explicacion': 'AVG() calcula el promedio de los valores.'},
            {'texto': '¿Qué es un VIEW en SQL?', 'opciones': [('Una tabla virtual basada en una consulta', True), ('Una tabla temporal', False), ('Un índice', False), ('Una restricción', False)], 'explicacion': 'VIEW es una tabla virtual que no almacena datos.'},
            {'texto': '¿Cuál es el comando para limitar el número de resultados?', 'opciones': [('LIMIT', True), ('TOP', False), ('MAX', False), ('RESTRICT', False)], 'explicacion': 'LIMIT restringe el número de filas devueltas.'},
            {'texto': '¿Qué hace UNION?', 'opciones': [('Combina resultados de dos consultas', True), ('Une tablas', False), ('Concatena strings', False), ('Agrega columnas', False)], 'explicacion': 'UNION combina los resultados de dos o más SELECT.'},
            {'texto': '¿Cuál es la función para sumar valores?', 'opciones': [('SUM()', True), ('ADD()', False), ('TOTAL()', False), ('PLUS()', False)], 'explicacion': 'SUM() calcula la suma de los valores de una columna.'},
            {'texto': '¿Qué es NULL en SQL?', 'opciones': [('Un valor desconocido o ausente', True), ('Cero', False), ('Cadena vacía', False), ('Espacio en blanco', False)], 'explicacion': 'NULL representa un valor desconocido o ausente.'},
            {'texto': '¿Cuál es el operador para buscar patrones?', 'opciones': [('LIKE', True), ('MATCHES', False), ('CONTAINS', False), ('REGEX', False)], 'explicacion': 'LIKE busca patrones con comodines % y _.'},
            {'texto': '¿Qué hace TRUNCATE TABLE?', 'opciones': [('Elimina todos los registros sin registrar', True), ('Elimina la tabla', False), ('Elimina registros uno por uno', False), ('Vacía la papelera', False)], 'explicacion': 'TRUNCATE elimina todos los registros de forma rápida.'},
            {'texto': '¿Cuál es la función para obtener el valor mínimo?', 'opciones': [('MIN()', True), ('LOWEST()', False), ('BOTTOM()', False), ('SMALLEST()', False)], 'explicacion': 'MIN() devuelve el valor mínimo de una columna.'},
            {'texto': '¿Qué es una transacción en SQL?', 'opciones': [('Un grupo de operaciones que se ejecutan como una unidad', True), ('Una consulta', False), ('Un índice', False), ('Una tabla temporal', False)], 'explicacion': 'Una transacción es un conjunto de operaciones atómicas.'},
            {'texto': '¿Cuál es el comando para confirmar una transacción?', 'opciones': [('COMMIT', True), ('CONFIRM', False), ('SAVE', False), ('APPLY', False)], 'explicacion': 'COMMIT guarda los cambios de la transacción.'},
            {'texto': '¿Qué hace ROLLBACK?', 'opciones': [('Deshace los cambios de una transacción', True), ('Confirma cambios', False), ('Elimina la tabla', False), ('Reinicia la conexión', False)], 'explicacion': 'ROLLBACK deshace los cambios no confirmados.'},
            {'texto': '¿Cuál es el operador para negar una condición?', 'opciones': [('NOT', True), ('!', False), ('NEGATE', False), ('EXCLUDE', False)], 'explicacion': 'NOT niega una condición booleana.'},
            {'texto': '¿Qué es un stored procedure?', 'opciones': [('Un conjunto de instrucciones SQL guardadas', True), ('Una tabla', False), ('Un índice', False), ('Una vista', False)], 'explicacion': 'Un stored procedure es código SQL precompilado y guardado.'},
            {'texto': '¿Cuál es la cláusula para combinar tablas?', 'opciones': [('JOIN', True), ('COMBINE', False), ('MERGE', False), ('LINK', False)], 'explicacion': 'JOIN combina filas de dos o más tablas.'},
            {'texto': '¿Qué hace BETWEEN?', 'opciones': [('Filtra valores en un rango', True), ('Calcula diferencia', False), ('Une tablas', False), ('Ordena resultados', False)], 'explicacion': 'BETWEEN selecciona valores dentro de un rango.'},
            {'texto': '¿Cuál es el comando para crear un índice?', 'opciones': [('CREATE INDEX', True), ('ADD INDEX', False), ('NEW INDEX', False), ('MAKE INDEX', False)], 'explicacion': 'CREATE INDEX crea un índice en una tabla.'},
            {'texto': '¿Qué es normalización en bases de datos?', 'opciones': [('Organizar datos para reducir redundancia', True), ('Eliminar datos duplicados', False), ('Crear índices', False), ('Hacer copias de seguridad', False)], 'explicacion': 'Normalización organiza las tablas para minimizar redundancia.'},
            {'texto': '¿Cuál es el resultado de: SELECT * FROM tabla WHERE 1=1?', 'opciones': [('Todos los registros', True), ('Ningún registro', False), ('Error', False), ('Solo el primer registro', False)], 'explicacion': '1=1 siempre es verdadero, devuelve todos los registros.'},
            {'texto': '¿Qué hace COALESCE()?', 'opciones': [('Devuelve el primer valor no NULL', True), ('Concatena valores', False), ('Cuenta valores', False), ('Suma valores', False)], 'explicacion': 'COALESCE devuelve el primer valor no NULL de la lista.'},
            {'texto': '¿Cuál es el tipo de dato para números enteros?', 'opciones': [('INT', True), ('NUMBER', False), ('INTEGER', True), ('NUM', False)], 'explicacion': 'INT o INTEGER almacenan números enteros.'},
            {'texto': '¿Qué es ACID en bases de datos?', 'opciones': [('Atomicity, Consistency, Isolation, Durability', True), ('Un tipo de índice', False), ('Un comando SQL', False), ('Un tipo de join', False)], 'explicacion': 'ACID son propiedades de transacciones confiables.'},
            {'texto': '¿Cuál es el comando para renombrar una tabla?', 'opciones': [('ALTER TABLE RENAME TO', True), ('RENAME TABLE', False), ('CHANGE TABLE NAME', False), ('MODIFY TABLE NAME', False)], 'explicacion': 'ALTER TABLE con RENAME TO cambia el nombre de la tabla.'},
            {'texto': '¿Qué hace RIGHT JOIN?', 'opciones': [('Devuelve todos los registros de la tabla derecha', True), ('Devuelve solo coincidencias', False), ('Devuelve todos los de la izquierda', False), ('Devuelve registros sin coincidencia', False)], 'explicacion': 'RIGHT JOIN devuelve todos los registros de la tabla derecha.'},
            {'texto': '¿Cuál es la función para convertir tipos de datos?', 'opciones': [('CAST()', True), ('CONVERT()', True), ('CHANGE()', False), ('TRANSFORM()', False)], 'explicacion': 'CAST() o CONVERT() convierten un tipo de dato a otro.'},
            {'texto': '¿Qué es un trigger en SQL?', 'opciones': [('Código que se ejecuta automáticamente ante eventos', True), ('Un índice', False), ('Una restricción', False), ('Una tabla', False)], 'explicacion': 'Un trigger se ejecuta automáticamente en INSERT, UPDATE o DELETE.'},
            {'texto': '¿Cuál es el comando para conceder permisos?', 'opciones': [('GRANT', True), ('PERMIT', False), ('ALLOW', False), ('GIVE', False)], 'explicacion': 'GRANT concede permisos a usuarios.'},
            {'texto': '¿Qué hace EXISTS?', 'opciones': [('Verifica si una subconsulta devuelve filas', True), ('Crea una tabla', False), ('Verifica si una tabla existe', False), ('Inserta registros', False)], 'explicacion': 'EXISTS devuelve true si la subconsulta tiene resultados.'},
            {'texto': '¿Cuál es el comando para revocar permisos?', 'opciones': [('REVOKE', True), ('DENY', False), ('REMOVE', False), ('DELETE', False)], 'explicacion': 'REVOKE revoca permisos previamente concedidos.'},
        ]
    },
    {
        'nombre': 'HTML/CSS',
        'descripcion': 'Preguntas sobre HTML y CSS para desarrollo web',
        'icono': 'fab fa-html5',
        'color': '#e34c26',
        'preguntas': [
            {'texto': '¿Cuál es la etiqueta correcta para el título principal?', 'opciones': [('<h1>', True), ('<title>', False), ('<header>', False), ('<heading>', False)], 'explicacion': '<h1> es la etiqueta para el título principal de la página.'},
            {'texto': '¿Qué propiedad CSS se usa para cambiar el color de texto?', 'opciones': [('color', True), ('text-color', False), ('font-color', False), ('foreground', False)], 'explicacion': 'color es la propiedad CSS para el color del texto.'},
            {'texto': '¿Cuál es la etiqueta para crear un enlace?', 'opciones': [('<a>', True), ('<link>', False), ('<href>', False), ('<url>', False)], 'explicacion': '<a> con el atributo href crea un hipervínculo.'},
            {'texto': '¿Qué propiedad CSS se usa para el fondo?', 'opciones': [('background', True), ('bgcolor', False), ('back-color', False), ('bg', False)], 'explicacion': 'background o background-color establece el color de fondo.'},
            {'texto': '¿Cuál es la etiqueta para una imagen?', 'opciones': [('<img>', True), ('<image>', False), ('<pic>', False), ('<src>', False)], 'explicacion': '<img> con el atributo src inserta una imagen.'},
            {'texto': '¿Qué significa CSS?', 'opciones': [('Cascading Style Sheets', True), ('Computer Style Sheets', False), ('Creative Style Sheets', False), ('Colorful Style Sheets', False)], 'explicacion': 'CSS significa Cascading Style Sheets.'},
            {'texto': '¿Cuál es la propiedad para el tamaño de fuente?', 'opciones': [('font-size', True), ('text-size', False), ('font-height', False), ('size', False)], 'explicacion': 'font-size establece el tamaño de la fuente.'},
            {'texto': '¿Qué etiqueta se usa para una lista desordenada?', 'opciones': [('<ul>', True), ('<ol>', False), ('<list>', False), ('<dl>', False)], 'explicacion': '<ul> crea una lista desordenada con viñetas.'},
            {'texto': '¿Cuál es la propiedad para el margen exterior?', 'opciones': [('margin', True), ('padding', False), ('border', False), ('spacing', False)], 'explicacion': 'margin establece el margen exterior del elemento.'},
            {'texto': '¿Qué etiqueta define una tabla?', 'opciones': [('<table>', True), ('<tb>', False), ('<grid>', False), ('<matrix>', False)], 'explicacion': '<table> define una tabla HTML.'},
            {'texto': '¿Cuál es la propiedad para el relleno interior?', 'opciones': [('padding', True), ('margin', False), ('border', False), ('spacing', False)], 'explicacion': 'padding establece el relleno interior del elemento.'},
            {'texto': '¿Qué etiqueta se usa para un formulario?', 'opciones': [('<form>', True), ('<input>', False), ('<field>', False), ('<data>', False)], 'explicacion': '<form> define un formulario HTML.'},
            {'texto': '¿Cuál es la propiedad para el ancho?', 'opciones': [('width', True), ('size', False), ('length', False), ('horizontal', False)], 'explicacion': 'width establece el ancho de un elemento.'},
            {'texto': '¿Qué etiqueta crea un campo de entrada de texto?', 'opciones': [('<input type="text">', True), ('<textfield>', False), ('<text>', False), ('<input text>', False)], 'explicacion': '<input type="text"> crea un campo de texto.'},
            {'texto': '¿Cuál es la propiedad para la altura?', 'opciones': [('height', True), ('size', False), ('length', False), ('vertical', False)], 'explicacion': 'height establece la altura de un elemento.'},
            {'texto': '¿Qué valor de display oculta un elemento?', 'opciones': [('none', True), ('hidden', False), ('invisible', False), ('hide', False)], 'explicacion': 'display: none oculta completamente el elemento.'},
            {'texto': '¿Cuál es la etiqueta para un párrafo?', 'opciones': [('<p>', True), ('<paragraph>', False), ('<text>', False), ('<para>', False)], 'explicacion': '<p> define un párrafo.'},
            {'texto': '¿Qué propiedad se usa para el borde?', 'opciones': [('border', True), ('outline', False), ('frame', False), ('edge', False)], 'explicacion': 'border establece las propiedades del borde.'},
            {'texto': '¿Cuál es la etiqueta para un div?', 'opciones': [('<div>', True), ('<section>', False), ('<container>', False), ('<block>', False)], 'explicacion': '<div> define una sección o contenedor genérico.'},
            {'texto': '¿Qué propiedad controla el desbordamiento?', 'opciones': [('overflow', True), ('scroll', False), ('clip', False), ('hide', False)], 'explicacion': 'overflow controla el contenido que desborda.'},
            {'texto': '¿Cuál es la etiqueta para un salto de línea?', 'opciones': [('<br>', True), ('<break>', False), ('<newline>', False), ('<lb>', False)], 'explicacion': '<br> inserta un salto de línea.'},
            {'texto': '¿Qué propiedad se usa para flexbox?', 'opciones': [('display: flex', True), ('flexbox: true', False), ('layout: flex', False), ('display: flexbox', False)], 'explicacion': 'display: flex activa el modelo de flexbox.'},
            {'texto': '¿Cuál es la etiqueta para un encabezado?', 'opciones': [('<header>', True), ('<head>', False), ('<heading>', False), ('<top>', False)], 'explicacion': '<header> define el encabezado de una sección.'},
            {'texto': '¿Qué propiedad alinea texto horizontalmente?', 'opciones': [('text-align', True), ('align', False), ('text-position', False), ('horizontal-align', False)], 'explicacion': 'text-align alinea el texto horizontalmente.'},
            {'texto': '¿Cuál es la etiqueta para el cuerpo del documento?', 'opciones': [('<body>', True), ('<main>', False), ('<content>', False), ('<page>', False)], 'explicacion': '<body> contiene el contenido visible de la página.'},
            {'texto': '¿Qué propiedad se usa para grid?', 'opciones': [('display: grid', True), ('grid: true', False), ('layout: grid', False), ('display: gridbox', False)], 'explicacion': 'display: grid activa el modelo de grid.'},
            {'texto': '¿Cuál es la etiqueta para un script?', 'opciones': [('<script>', True), ('<javascript>', False), ('<js>', False), ('<code>', False)], 'explicacion': '<script> incluye código JavaScript.'},
            {'texto': '¿Qué propiedad establece la posición?', 'opciones': [('position', True), ('location', False), ('place', False), ('align', False)], 'explicacion': 'position establece el método de posicionamiento.'},
            {'texto': '¿Cuál es la etiqueta para metadatos?', 'opciones': [('<meta>', True), ('<metadata>', False), ('<info>', False), ('<data>', False)], 'explicacion': '<meta> define metadatos del documento.'},
            {'texto': '¿Qué valor de position es relativo al viewport?', 'opciones': [('fixed', True), ('absolute', False), ('relative', False), ('static', False)], 'explicacion': 'position: fixed posiciona relativo al viewport.'},
            {'texto': '¿Cuál es la etiqueta para un enlace externo CSS?', 'opciones': [('<link>', True), ('<style>', False), ('<css>', False), ('<stylesheet>', False)], 'explicacion': '<link rel="stylesheet"> enlaza un archivo CSS externo.'},
            {'texto': '¿Qué propiedad establece el z-index?', 'opciones': [('z-index', True), ('layer', False), ('depth', False), ('stack', False)], 'explicacion': 'z-index controla el orden de apilamiento.'},
            {'texto': '¿Cuál es la etiqueta para una lista ordenada?', 'opciones': [('<ol>', True), ('<ul>', False), ('<list>', False), ('<dl>', False)], 'explicacion': '<ol> crea una lista ordenada numerada.'},
            {'texto': '¿Qué propiedad se usa para transiciones?', 'opciones': [('transition', True), ('animate', False), ('effect', False), ('change', False)], 'explicacion': 'transition define transiciones suaves.'},
            {'texto': '¿Cuál es la etiqueta para un botón?', 'opciones': [('<button>', True), ('<btn>', False), ('<input type="button">', True), ('<click>', False)], 'explicacion': '<button> o <input type="button"> crean botones.'},
            {'texto': '¿Qué propiedad se usa para animaciones?', 'opciones': [('animation', True), ('animate', False), ('motion', False), ('effect', False)], 'explicacion': 'animation define animaciones CSS.'},
            {'texto': '¿Cuál es la etiqueta para un checkbox?', 'opciones': [('<input type="checkbox">', True), ('<checkbox>', False), ('<check>', False), ('<input checkbox>', False)], 'explicacion': '<input type="checkbox"> crea un checkbox.'},
            {'texto': '¿Qué propiedad establece la opacidad?', 'opciones': [('opacity', True), ('transparent', False), ('alpha', False), ('visibility', False)], 'explicacion': 'opacity establece el nivel de transparencia.'},
            {'texto': '¿Cuál es la etiqueta para un dropdown?', 'opciones': [('<select>', True), ('<dropdown>', False), ('<option>', False), ('<list>', False)], 'explicacion': '<select> con <option> crea un dropdown.'},
            {'texto': '¿Qué propiedad establece la visibilidad?', 'opciones': [('visibility', True), ('display', False), ('visible', False), ('show', False)], 'explicacion': 'visibility controla si el elemento es visible.'},
            {'texto': '¿Cuál es la etiqueta para navegación?', 'opciones': [('<nav>', True), ('<navigation>', False), ('<menu>', False), ('<links>', False)], 'explicacion': '<nav> define una sección de navegación.'},
            {'texto': '¿Qué propiedad establece el cursor?', 'opciones': [('cursor', True), ('pointer', False), ('mouse', False), ('hover', False)], 'explicacion': 'cursor establece el tipo de cursor del mouse.'},
            {'texto': '¿Cuál es la etiqueta para un artículo?', 'opciones': [('<article>', True), ('<post>', False), ('<content>', False), ('<entry>', False)], 'explicacion': '<article> define contenido independiente.'},
            {'texto': '¿Qué pseudo-clase se usa al pasar el mouse?', 'opciones': [(':hover', True), (':mouseover', False), (':mouse', False), (':enter', False)], 'explicacion': ':hover aplica estilos al pasar el mouse.'},
            {'texto': '¿Cuál es la etiqueta para una sección?', 'opciones': [('<section>', True), ('<div>', False), ('<part>', False), ('<block>', False)], 'explicacion': '<section> define una sección temática.'},
            {'texto': '¿Qué pseudo-clase se usa para el estado activo?', 'opciones': [(':active', True), (':click', False), (':pressed', False), (':down', False)], 'explicacion': ':active aplica estilos al hacer clic.'},
            {'texto': '¿Cuál es la etiqueta para el pie de página?', 'opciones': [('<footer>', True), ('<foot>', False), ('<bottom>', False), ('<end>', False)], 'explicacion': '<footer> define el pie de página.'},
            {'texto': '¿Qué propiedad establece el modelo de caja?', 'opciones': [('box-sizing', True), ('box-model', False), ('sizing', False), ('box', False)], 'explicacion': 'box-sizing controla cómo se calcula el tamaño.'},
            {'texto': '¿Cuál es la etiqueta para texto importante?', 'opciones': [('<strong>', True), ('<b>', False), ('<important>', False), ('<bold>', False)], 'explicacion': '<strong> indica texto con importancia semántica.'},
            {'texto': '¿Qué propiedad establece la sombra de caja?', 'opciones': [('box-shadow', True), ('shadow', False), ('drop-shadow', False), ('element-shadow', False)], 'explicacion': 'box-shadow añade sombra a un elemento.'},
            {'texto': '¿Cuál es la etiqueta para texto enfatizado?', 'opciones': [('<em>', True), ('<i>', False), ('<italic>', False), ('<emphasis>', False)], 'explicacion': '<em> indica texto con énfasis semántico.'},
        ]
    }
]


def crear_categorias_y_preguntas():
    """Crea las categorías y preguntas en la base de datos"""
    total_preguntas = 0
    total_opciones = 0
    
    for cat_data in CATEGORIAS_DATA:
        # Crear o actualizar categoría
        categoria, created = Categoria.objects.get_or_create(
            nombre=cat_data['nombre'],
            defaults={
                'descripcion': cat_data['descripcion'],
                'icono': cat_data['icono'],
                'color': cat_data['color']
            }
        )
        
        if created:
            print(f"✓ Categoría creada: {categoria.nombre}")
        else:
            print(f"→ Categoría ya existe: {categoria.nombre}")
        
        # Crear preguntas
        preguntas_creadas = 0
        for i, preg_data in enumerate(cat_data['preguntas']):
            # Verificar si la pregunta ya existe
            if Pregunta.objects.filter(texto=preg_data['texto'], categoria=categoria).exists():
                continue
            
            # Crear pregunta
            pregunta = Pregunta.objects.create(
                categoria=categoria,
                texto=preg_data['texto'],
                explicacion=preg_data['explicacion'],
                dificultad=random.choice(['facil', 'medio', 'dificil']),
                puntos=random.choice([5, 10, 15, 20])
            )
            preguntas_creadas += 1
            total_preguntas += 1
            
            # Crear opciones
            for j, (texto_opcion, es_correcta) in enumerate(preg_data['opciones']):
                OpcionRespuesta.objects.create(
                    pregunta=pregunta,
                    texto=texto_opcion,
                    es_correcta=es_correcta,
                    orden=j
                )
                total_opciones += 1
        
        print(f"  → {preguntas_creadas} preguntas nuevas creadas")
    
    return total_preguntas, total_opciones


def actualizar_tipos_examen():
    """Actualiza los tipos de examen para incluir todas las categorías"""
    tipos_examen = TipoExamen.objects.all()
    categorias = Categoria.objects.all()
    
    for tipo in tipos_examen:
        tipo.categorias.set(categorias)
        print(f"✓ Tipo de examen '{tipo.nombre}' actualizado con todas las categorías")


if __name__ == '__main__':
    print("=" * 60)
    print("GENERADOR DE PREGUNTAS PARA EVALUACIONES")
    print("=" * 60)
    
    # Crear categorías y preguntas
    total_preguntas, total_opciones = crear_categorias_y_preguntas()
    
    # Actualizar tipos de examen
    print("\nActualizando tipos de examen...")
    actualizar_tipos_examen()
    
    # Resumen
    print("\n" + "=" * 60)
    print("RESUMEN")
    print("=" * 60)
    print(f"Total de categorías: {Categoria.objects.count()}")
    print(f"Total de preguntas creadas: {total_preguntas}")
    print(f"Total de preguntas en BD: {Pregunta.objects.count()}")
    print(f"Total de opciones de respuesta: {OpcionRespuesta.objects.count()}")
    print("=" * 60)
    print("✓ Proceso completado exitosamente")
