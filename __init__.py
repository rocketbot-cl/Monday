# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")

Para instalar librerias se debe ingresar por terminal a la carpeta "libs"
    pip install <package> -t .
"""

import hashlib
import json
import os
import sys

base_path = tmp_global_obj["basepath"]
cur_path = base_path + "modules" + os.sep + "Monday" + os.sep + "libs" + os.sep
if cur_path not in sys.path:
    sys.path.append(cur_path)


from MondayClient import MondayClient

module = GetParams("module")
session = GetParams("session")
if not session:
    session = "default"


global mod_monday_session
try:
    if not mod_monday_session:  # type:ignore
        mod_monday_session = {}
except NameError:
    mod_monday_session = {}


if module == "setCredentials":
    api_token = GetParams("api_token")
    res = GetParams("res")

    try:
        client = MondayClient(api_token=api_token)
        is_connected = client.test_connection()
        if is_connected:
            mod_monday_session[session] = client

        SetVar(res, is_connected)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module != "setCredentials":
    try:
        mod_monday_session[session]
    except:
        raise Exception("Must be connected before executing any command...")


if module == "triggerBoard":
    board_id = GetParams("board_id")
    state_var = GetParams("state_var")
    res = GetParams("res")
    if not state_var:
        state_var = "__monday_trigger_board_{}_{}".format(session, board_id)

    try:
        current = mod_monday_session[session].get_board_updated_at(board_id)
        try:
            last = GetVar(state_var)
        except Exception:
            last = None

        fired = False
        if last is None:
            SetVar(state_var, current)
        elif str(last) != str(current):
            fired = True
            SetVar(state_var, current)

        SetVar(res, fired)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "triggerItemColumnValue":
    item_id = GetParams("item_id")
    column_id = GetParams("column_id")
    expected_value = GetParams("expected_value")
    state_var = GetParams("state_var")
    res = GetParams("res")
    if not state_var:
        state_var = "__monday_trigger_item_col_{}_{}_{}".format(
            session, item_id, column_id
        )

    try:
        value_data = mod_monday_session[session].get_item_column_value(item_id, column_id)
        column = value_data.get("column", {})
        value_for_fingerprint = column.get("value")
        if isinstance(value_for_fingerprint, str) and value_for_fingerprint.strip() != "":
            try:
                value_for_fingerprint = json.loads(value_for_fingerprint)
            except Exception:
                pass

        fingerprint_data = {
            "text": column.get("text"),
            "value": value_for_fingerprint,
        }
        encoded = json.dumps(fingerprint_data, sort_keys=True, ensure_ascii=False)
        fingerprint = hashlib.sha1(encoded.encode("utf-8")).hexdigest()

        try:
            last = GetVar(state_var)
        except Exception:
            last = None

        changed = last is not None and str(last) != fingerprint

        matches_expected = True
        if expected_value is not None and str(expected_value) != "":
            expected_str = str(expected_value).strip()
            text_val = str(column.get("text") or "").strip()
            raw_val = str(column.get("value") or "").strip()
            matches_expected = (
                expected_str.lower() == text_val.lower()
                or expected_str.lower() == raw_val.lower()
            )

        fired = False
        if last is None:
            SetVar(state_var, fingerprint)
        elif changed:
            SetVar(state_var, fingerprint)
            fired = matches_expected

        SetVar(res, fired)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "listBoards":
    limit = GetParams("limit")
    res = GetParams("res")

    try:
        limit_num = int(limit) if limit else 25
        boards = mod_monday_session[session].list_boards(limit=limit_num)
        SetVar(res, boards)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "listBoardItems":
    board_id = GetParams("board_id")
    limit = GetParams("limit")
    res = GetParams("res")

    try:
        limit_num = int(limit) if limit else 25
        items = mod_monday_session[session].list_board_items(board_id=board_id, limit=limit_num)
        SetVar(res, items)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "listBoardGroups":
    board_id = GetParams("board_id")
    res = GetParams("res")

    try:
        groups = mod_monday_session[session].list_board_groups(board_id=board_id)
        SetVar(res, groups)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "listBoardColumns":
    board_id = GetParams("board_id")
    res = GetParams("res")

    try:
        columns = mod_monday_session[session].list_board_columns(board_id=board_id)
        SetVar(res, columns)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "createBoard":
    board_name = GetParams("board_name")
    board_kind = GetParams("board_kind") or "public"
    workspace_id = GetParams("workspace_id")
    res = GetParams("res")

    try:
        board = mod_monday_session[session].create_board(
            name=board_name,
            board_kind=board_kind,
            workspace_id=workspace_id,
        )
        SetVar(res, board)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "createItem":
    board_id = GetParams("board_id")
    item_name = GetParams("item_name")
    group_id = GetParams("group_id")
    column_values = GetParams("column_values")
    res = GetParams("res")

    try:
        item = mod_monday_session[session].create_item(
            board_id=board_id,
            item_name=item_name,
            group_id=group_id,
            column_values=column_values,
        )
        SetVar(res, item)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "getItemColumnValue":
    item_id = GetParams("item_id")
    column_id = GetParams("column_id")
    res = GetParams("res")

    try:
        value_data = mod_monday_session[session].get_item_column_value(item_id=item_id, column_id=column_id)
        SetVar(res, value_data)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "updateItemColumnValue":
    board_id = GetParams("board_id")
    item_id = GetParams("item_id")
    column_id = GetParams("column_id")
    value = GetParams("value")
    res = GetParams("res")

    try:
        result = mod_monday_session[session].update_item_column_value(
            board_id=board_id,
            item_id=item_id,
            column_id=column_id,
            value=value,
        )
        SetVar(res, result)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "uploadFileToItemColumn":
    item_id = GetParams("item_id")
    column_id = GetParams("column_id")
    file_path = GetParams("file_path")
    res = GetParams("res")

    try:
        result = mod_monday_session[session].upload_file_to_item_column(
            item_id=item_id,
            column_id=column_id,
            file_path=file_path,
        )
        SetVar(res, result)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e


if module == "addColumnToBoard":
    board_id = GetParams("board_id")
    title = GetParams("title")
    column_type = GetParams("column_type") or "text"
    defaults = GetParams("defaults")
    res = GetParams("res")

    try:
        result = mod_monday_session[session].add_column_to_board(
            board_id=board_id,
            title=title,
            column_type=column_type,
            defaults=defaults,
        )
        SetVar(res, result)
    except Exception as e:
        SetVar(res, False)
        print("\x1B[" + "31;40mAn error occurred\x1B[" + "0m")
        PrintException()
        raise e
