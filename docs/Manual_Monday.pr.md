



# Monday
  
Modulo para conectar e automatizar quadros e itens do monday.com no Rocketbot.  

*Read this in other languages: [English](Manual_Monday.md), [Português](Manual_Monday.pr.md), [Español](Manual_Monday.es.md)*
  
![banner](imgs/Banner_Monday.jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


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
- 
Se um quadro, item, coluna ou workspace nao estiver visivel para esse usuario no monday.com, a API nao conseguira acessa-lo.
- Para criar um item em um grupo especifico, primeiro use **List Board Groups** com o ID do quadro e copie o `id` do grupo. Se `group_id` ficar vazio em **Criar Item**, monday.com cria o item no grupo padrao do quadro.
- Para comandos que atualizam colunas complexas, como status, date, people, dropdown ou timeline, o monday.com pode exigir um valor JSON no formato esperado pela API.
- Os comandos **Trigger Board** e **Trigger Item Column Value** salvam um estado interno em uma variavel do Rocketbot. A primeira execucao salva o estado atual e normalmente retorna `False`; as proximas execucoes retornam `True` quando uma mudanca for detectada.

## Descrição do comando

### Definir credenciais
  
Configure o token API do Monday
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|api_token|Token de API gerado no monday.com|Monday API token|
|session|Identificador de sessao opcional|session|
|Resultado||res|

### Trigger Board
  
Retorna True quando o quadro muda
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||123456789|
|state_var (opcional)||state_var|
|session||session|
|Resultado||res|

### Trigger Item Column Value
  
Retorna True quando muda o valor da coluna
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|expected_value (opcional)||Expected value (optional)|
|state_var (opcional)||state_var|
|session||session|
|Resultado||res|

### List Boards
  
Lista quadros
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|limit||25|
|session||session|
|Resultado||res|

### List Board Items
  
Lista itens de um quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|limit||25|
|session||session|
|Resultado||res|

### List Board Groups
  
Lista os grupos de um quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Resultado||res|

### List Board Columns
  
Lista colunas de um quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Resultado||res|

### Create Board
  
Cria um novo quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_name||Board name|
|board_kind (public/private/share)||public|
|workspace_id (opcional)||workspace_id (optional)|
|session||session|
|Resultado||res|

### Criar Item
  
Cria um item em um quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|Nome do Item||Item Name|
|ID do Grupo|Opcional, se não especificado será adicionado ao grupo principal|Group ID|
|column_values (opcional)|JSON com valores iniciais das colunas|{"status":"Done","date":"2026-05-28"}|
|session||session|
|Resultado||res|

### Get an Item's Column Value
  
Obtem o valor de uma coluna de um item
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|session||session|
|Resultado||res|

### Update an Item's Column Value
  
Atualiza o valor da coluna de um item
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|item_id||item_id|
|column_id||column_id|
|value|Texto simples ou JSON para status, people, date, etc.|Simple text or JSON string|
|session||session|
|Resultado||res|

### Upload File to an Item's Column
  
Envia arquivo para uma coluna de arquivos
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|item_id||item_id|
|column_id||files|
|file_path||C:/path/file.pdf|
|session||session|
|Resultado||res|

### Add Column to Board
  
Cria uma nova coluna no quadro
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|board_id||board_id|
|title||Column title|
|column_type|Exemplos text, status, people, date, numbers|text|
|defaults (opcional)||JSON defaults (optional)|
|session||session|
|Resultado||res|
