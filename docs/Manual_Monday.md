



# Monday
  
Module to connect and automate monday.com boards and items from Rocketbot.  

*Read this in other languages: [English](Manual_Monday.md), [Português](Manual_Monday.pr.md), [Español](Manual_Monday.es.md)*
  
![banner](imgs/Banner_Monday.jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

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
- If a
 board, item, column, or workspace is not visible to that user in monday.com, the API will not be able to access it.
- To create an item in a specific group, first use **List Board Groups** with the board ID and copy the group `id`. If `group_id` is empty in **Create Item**, monday.com creates the item in the board default group.
- For commands that update complex columns, such as status, date, people, dropdown, or timeline, monday.com may require a JSON value in the format expected by its API.
- The **Trigger Board** and **Trigger Item Column Value** commands store an internal state in a Rocketbot variable. The first execution saves the current state and normally returns `False`; later executions return `True` when a change is detected.


## Description of the commands

### Set credentials
  
Set Monday API token
|Parameters|Description|example|
| --- | --- | --- |
|api_token|API token generated in monday.com|Monday API token|
|session|Optional session identifier|session|
|Result||res|

### Trigger Board
  
Returns True when board changes
|Parameters|Description|example|
| --- | --- | --- |
|board_id||123456789|
|state_var (optional)||state_var|
|session||session|
|Result||res|

### Trigger Item Column Value
  
Returns True when item column changes
|Parameters|Description|example|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|expected_value (optional)||Expected value (optional)|
|state_var (optional)||state_var|
|session||session|
|Result||res|

### List Boards
  
List boards
|Parameters|Description|example|
| --- | --- | --- |
|limit||25|
|session||session|
|Result||res|

### List Board Items
  
List items from a board
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|limit||25|
|session||session|
|Result||res|

### List Board Groups
  
List groups from a board
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Result||res|

### List Board Columns
  
List columns from a board
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|session||session|
|Result||res|

### Create Board
  
Create a new board
|Parameters|Description|example|
| --- | --- | --- |
|board_name||Board name|
|board_kind (public/private/share)||public|
|workspace_id (optional)||workspace_id (optional)|
|session||session|
|Result||res|

### Create Item
  
Create Item in a Board
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|Item Name||Item Name|
|Group ID|Optional, if not specified it will be added to the main group|Group ID|
|column_values (optional)|JSON with initial column values|{"status":"Done","date":"2026-05-28"}|
|session||session|
|Result||res|

### Get an Item's Column Value
  
Get one column value from an item
|Parameters|Description|example|
| --- | --- | --- |
|item_id||item_id|
|column_id||column_id|
|session||session|
|Result||res|

### Update an Item's Column Value
  
Update one column value in an item
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|item_id||item_id|
|column_id||column_id|
|value|Simple text or JSON for status, people, date, etc.|Simple text or JSON string|
|session||session|
|Result||res|

### Upload File to an Item's Column
  
Upload a file to a files column
|Parameters|Description|example|
| --- | --- | --- |
|item_id||item_id|
|column_id||files|
|file_path||C:/path/file.pdf|
|session||session|
|Result||res|

### Add Column to Board
  
Create a new column in a board
|Parameters|Description|example|
| --- | --- | --- |
|board_id||board_id|
|title||Column title|
|column_type|Examples text, status, people, date, numbers|text|
|defaults (optional)||JSON defaults (optional)|
|session||session|
|Result||res|
