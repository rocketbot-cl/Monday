## How to use this module

Before using this module, you need an active monday.com account and an API token with access to the boards you want to automate.

1. Sign in to monday.com with the user that will execute the automations.
2. Click your profile picture in the lower-left corner.
3. Go to **Administration**. If you do not see this option, your user may not have admin permissions.
4. Open the **API** section.
5. Copy the API v2 token. Keep this value private.
6. In Rocketbot, use the **Set credentials** command.
7. Paste the API token in the **api_token** field.
8. Optionally, enter a **session** name. If you leave it empty, the module uses the default session.
9. In **res**, enter the Rocketbot variable where the connection result will be saved.

If the connection is successful, the result variable will contain `True`. After that, you can use the other commands with the same session.

### Notes

- The API token uses the monday.com permissions of the user that generated it.
- If a board, item, column, or workspace is not visible to that user in monday.com, the API will not be able to access it.
- To create an item in a specific group, first use **List Board Groups** with the board ID and copy the group `id`. If `group_id` is empty in **Create Item**, monday.com creates the item in the board default group.
- For commands that update complex columns, such as status, date, people, dropdown, or timeline, monday.com may require a JSON value in the format expected by its API.
- The **Trigger Board** and **Trigger Item Column Value** commands store an internal state in a Rocketbot variable. The first execution saves the current state and normally returns `False`; later executions return `True` when a change is detected.

---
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

- El token API usa los permisos de monday.com del usuario que lo genero.
- Si un tablero, item, columna o workspace no es visible para ese usuario en monday.com, la API no podra accederlo.
- Para crear un item en un grupo especifico, primero usa **List Board Groups** con el ID del tablero y copia el `id` del grupo. Si `group_id` queda vacio en **Crear Item**, monday.com crea el item en el grupo predeterminado del tablero.
- Para comandos que actualizan columnas complejas, como status, date, people, dropdown o timeline, monday.com puede requerir un valor JSON con el formato esperado por su API.
- Los comandos **Trigger Board** y **Trigger Item Column Value** guardan un estado interno en una variable de Rocketbot. La primera ejecucion guarda el estado actual y normalmente retorna `False`; las siguientes ejecuciones retornan `True` cuando detectan un cambio.

---
## Como usar este modulo

Antes de usar este modulo, voce precisa de uma conta ativa do monday.com e de um token API com acesso aos quadros que deseja automatizar.

1. Entre no monday.com com o usuario que executara as automacoes.
2. Clique na sua foto de perfil no canto inferior esquerdo.
3. Acesse **Administracao**. Se esta opcao nao aparecer, talvez seu usuario nao tenha permissoes de administrador.
4. Abra a secao **API**.
5. Copie o token API v2. Mantenha este valor privado.
6. No Rocketbot, use o comando **Definir credenciais**.
7. Cole o token API no campo **api_token**.
8. Opcionalmente, informe um nome de **session**. Se deixar vazio, o modulo usa a sessao default.
9. Em **res**, informe a variavel do Rocketbot onde sera salvo o resultado da conexao.

Se a conexao for bem-sucedida, a variavel de resultado tera o valor `True`. Depois disso, voce pode usar os outros comandos com a mesma sessao.

### Notas

- O token API usa as permissoes do monday.com do usuario que o gerou.
- Se um quadro, item, coluna ou workspace nao estiver visivel para esse usuario no monday.com, a API nao conseguira acessa-lo.
- Para criar um item em um grupo especifico, primeiro use **List Board Groups** com o ID do quadro e copie o `id` do grupo. Se `group_id` ficar vazio em **Criar Item**, monday.com cria o item no grupo padrao do quadro.
- Para comandos que atualizam colunas complexas, como status, date, people, dropdown ou timeline, o monday.com pode exigir um valor JSON no formato esperado pela API.
- Os comandos **Trigger Board** e **Trigger Item Column Value** salvam um estado interno em uma variavel do Rocketbot. A primeira execucao salva o estado atual e normalmente retorna `False`; as proximas execucoes retornam `True` quando uma mudanca for detectada.
