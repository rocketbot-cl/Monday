



# Monday
  
Modulo para conectar y automatizar tableros e items de monday.com desde Rocketbot.  

*Read this in other languages: [English](Manual_Monday.md), [Português](Manual_Monday.pr.md), [Español](Manual_Monday.es.md)*
  
![banner](imgs/Banner_Monday.jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Como usar este modulo

Antes de usar este modulo, necesitas una cuenta activa de monday.com y un token API con acceso a los tableros que quieres automatizar.

1. Inicia sesion en monday.com con el usuario que ejecutara las automatizaciones.
2. Haz click en tu foto de perfil en la esquina inferior izquierda.
3. Entra a **Administracion**. Si no ves esta opcion, es posible que tu usuario no tenga permisos de administrador.
4. Abre la seccion **API**.
5. Copia el token API v2. Guarda este valor de forma privada.
6. En Rocketbot, usa el comando **Establecer credenciales**.
7. Pega el token API en el campo **api_token**.
8. Opcionalmente, ingresa un nombre de **session**. Si lo dejas vacio, el modulo usa la sesion default.
9. En **res**, ingresa la variable de Rocketbot donde se guardara el resultado de la conexion.

Si la conexion es exitosa, la variable de resultado tendra el valor `True`. Despues de eso, puedes usar los otros comandos con la misma sesion.

### Notas

- El token API 
usa los permisos de monday.com del usuario que lo genero.
- Si un tablero, item, columna o workspace no es visible para ese usuario en monday.com, la API no podra accederlo.
- Para crear un item en un grupo especifico, primero usa **List Board Groups** con el ID del tablero y copia el `id` del grupo. Si `group_id` queda vacio en **Crear Item**, monday.com crea el item en el grupo predeterminado del tablero.
- Para comandos que actualizan columnas complejas, como status, date, people, dropdown o timeline, monday.com puede requerir un valor JSON con el formato esperado por su API.
- Los comandos **Trigger Board** y **Trigger Item Column Value** guardan un estado interno en una variable de Rocketbot. La primera ejecucion guarda el estado actual y normalmente retorna `False`; las siguientes ejecuciones retornan `True` cuando detectan un cambio.


## Descripción de los comandos

### Establecer credenciales
  
Configura el token API de Monday
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|api_token|Token de API generado en monday.com|Monday API token|
|session|Identificador de sesion opcional|session|
|Resultado||res|

### Trigger Board
  
Retorna True cuando cambia el tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||123456789|
|state_var (opcional)||state_var|
|session||session|
|Resultado||res|

### Trigger Item Column Value
  
Retorna True cuando cambia el valor de columna
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|expected_value (opcional)||Expected value (optional)|
|state_var (opcional)||state_var|
|session||session|
|Resultado||res|

### List Boards
  
Lista tableros
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|limit||25|
|session||session|
|Resultado||res|

### List Board Items
  
Lista items de un tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|limit||25|
|session||session|
|Resultado||res|

### List Board Groups
  
Lista los grupos de un tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Resultado||res|

### List Board Columns
  
Lista columnas de un tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Resultado||res|

### Create Board
  
Crea un nuevo tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_name||Board name|
|board_kind (public/private/share)||public|
|workspace_id (opcional)||workspace_id (optional)|
|session||session|
|Resultado||res|

### Crear Item
  
Crea un item en un tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|Nombre del Item||Item Name|
|ID del Grupo|Opcional, si no se especifica se añadirá al grupo principal|Group ID|
|column_values (opcional)|JSON con valores iniciales de columnas|{"status":"Done","date":"2026-05-28"}|
|session||session|
|Resultado||res|

### Get an Item's Column Value
  
Obtiene el valor de una columna de un item
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|session||session|
|Resultado||res|

### Update an Item's Column Value
  
Actualiza el valor de columna de un item
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|item_id||item_id|
|column_id||column_id|
|value|Texto simple o JSON para tipos como status, people, date, etc.|Simple text or JSON string|
|session||session|
|Resultado||res|

### Upload File to an Item's Column
  
Sube un archivo a una columna de archivos
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||files|
|file_path||C:/path/file.pdf|
|session||session|
|Resultado||res|

### Add Column to Board
  
Crea una nueva columna en el tablero
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|board_id||board_id|
|title||Column title|
|column_type|Ejemplos text, status, people, date, numbers|text|
|defaults (opcional)||JSON defaults (optional)|
|session||session|
|Resultado||res|
