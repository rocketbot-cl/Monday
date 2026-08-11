import ast
import json
import os

import requests


class MondayClient:
    def __init__(self, api_token, api_version="2024-10"):
        self.api_token = api_token
        self.api_url = "https://api.monday.com/v2"
        self.file_api_url = "https://api.monday.com/v2/file"
        self.api_version = api_version

    def _headers(self):
        return {
            "Authorization": self.api_token,
            "API-Version": self.api_version,
            "Content-Type": "application/json",
        }

    def graphql(self, query, variables=None):
        payload = {"query": query, "variables": variables or {}}
        response = requests.post(
            self.api_url,
            json=payload,
            headers=self._headers(),
            timeout=60,
        )

        if response.status_code >= 400:
            raise RuntimeError(
                "Monday API HTTP error {}: {}".format(response.status_code, response.text)
            )

        body = response.json()
        if body.get("errors"):
            raise RuntimeError("Monday API GraphQL error: {}".format(body["errors"]))

        return body.get("data", {})

    def test_connection(self):
        data = self.graphql("query { me { id name email } }")
        return data.get("me") is not None

    def list_boards(self, limit=25):
        query = """
        query ($limit: Int!) {
          boards(limit: $limit) {
            id
            name
            state
            board_kind
            updated_at
            workspace {
              id
              name
            }
          }
        }
        """
        data = self.graphql(query, {"limit": int(limit)})
        return data.get("boards", [])

    def list_board_items(self, board_id, limit=25):
        query = """
        query ($board_id: ID!, $limit: Int!) {
          boards(ids: [$board_id]) {
            id
            name
            items_page(limit: $limit) {
              items {
                id
                name
                column_values {
                  id
                }
              }
            }
          }
        }
        """
        data = self.graphql(query, {"board_id": str(board_id), "limit": int(limit)})
        boards = data.get("boards", [])
        if not boards:
            return []
        items = boards[0].get("items_page", {}).get("items", [])
        return [
          {
            "id": item.get("id"),
            "name": item.get("name"),
            "column_ids": [
              column.get("id") for column in item.get("column_values", [])
            ],
          }
          for item in items
        ]

    def list_board_groups(self, board_id):
        query = """
        query ($board_id: ID!) {
          boards(ids: [$board_id]) {
            id
            groups {
              id
              title
              color
              position
              deleted
              archived
            }
          }
        }
        """
        data = self.graphql(query, {"board_id": str(board_id)})
        boards = data.get("boards", [])
        if not boards:
            return []
        return boards[0].get("groups", [])

    def list_board_columns(self, board_id):
        query = """
        query ($board_id: ID!) {
          boards(ids: [$board_id]) {
            id
            columns {
              id
              title
            }
          }
        }
        """
        data = self.graphql(query, {"board_id": str(board_id)})
        boards = data.get("boards", [])
        if not boards:
            return []

        columns = boards[0].get("columns", [])
        return [
            {
                "id": column.get("id"),
                "name": column.get("title"),
            }
            for column in columns
        ]

    def create_board(self, name, board_kind="public", workspace_id=None):
        query = """
        mutation ($name: String!, $board_kind: BoardKind!, $workspace_id: ID) {
          create_board(board_name: $name, board_kind: $board_kind, workspace_id: $workspace_id) {
            id
            name
            board_kind
          }
        }
        """
        variables = {
            "name": name,
            "board_kind": str(board_kind).lower(),
            "workspace_id": str(workspace_id) if workspace_id else None,
        }
        data = self.graphql(query, variables)
        return data.get("create_board")

    def _parse_json_like(self, value):
        if value is None:
            return None

        if isinstance(value, (dict, list)):
            return value

        if isinstance(value, str):
            raw = value.strip()
            if raw == "":
                return None

            try:
                return json.loads(raw)
            except Exception:
                pass

            try:
                parsed = ast.literal_eval(raw)
                if isinstance(parsed, (dict, list)):
                    return parsed
            except Exception:
                pass

            return raw

        return value

    def _get_board_columns_metadata(self, board_id):
        query = """
        query ($board_id: ID!) {
          boards(ids: [$board_id]) {
            id
            columns {
              id
              title
              type
            }
          }
        }
        """
        data = self.graphql(query, {"board_id": str(board_id)})
        boards = data.get("boards", [])
        if not boards:
            return []
        return boards[0].get("columns", [])

    def _normalize_create_item_value(self, column_type, raw_value):
        parsed_value = self._parse_json_like(raw_value)
        if isinstance(parsed_value, (dict, list)):
            return parsed_value

        if not isinstance(parsed_value, str):
            return parsed_value

        value = parsed_value.strip()
        if value == "":
            return parsed_value

        col_type = str(column_type or "").lower()
        if col_type == "status":
            return {"label": value}

        if col_type == "date":
            return {"date": value}

        return parsed_value

    def _normalize_create_item_column_values(self, board_id, column_values):
        parsed = self._parse_json_like(column_values)
        if parsed is None:
            return None

        if not isinstance(parsed, dict):
            return parsed

        columns = self._get_board_columns_metadata(board_id)
        id_map = {}
        title_map = {}
        for col in columns:
            col_id = str(col.get("id") or "").strip()
            col_title = str(col.get("title") or "").strip().lower()
            if col_id:
                id_map[col_id] = col
            if col_title:
                title_map[col_title] = col

        normalized = {}
        for key, value in parsed.items():
            input_key = str(key).strip()
            col_meta = id_map.get(input_key)
            if col_meta is None:
                col_meta = title_map.get(input_key.lower())

            final_key = input_key
            col_type = ""
            if col_meta:
                final_key = str(col_meta.get("id") or input_key)
                col_type = str(col_meta.get("type") or "")

            normalized[final_key] = self._normalize_create_item_value(col_type, value)

        return normalized

    def create_item(self, board_id, item_name, group_id=None, column_values=None):
        query = """
        mutation ($board_id: ID!, $item_name: String!, $group_id: String, $column_values: JSON) {
          create_item(board_id: $board_id, item_name: $item_name, group_id: $group_id, column_values: $column_values) {
          id
          name
          }
        }
        """

        parsed_column_values = None
        normalized_column_values = self._normalize_create_item_column_values(
            board_id=board_id,
            column_values=column_values,
        )
        if normalized_column_values is not None:
            if isinstance(normalized_column_values, (dict, list)):
                parsed_column_values = json.dumps(
                    normalized_column_values,
                    ensure_ascii=False,
                )
            else:
                parsed_column_values = str(normalized_column_values)

        data = self.graphql(
          query,
          {
            "board_id": str(board_id),
            "item_name": str(item_name),
            "group_id": str(group_id) if group_id else None,
            "column_values": parsed_column_values,
          },
        )
        return data.get("create_item")

    def get_item_column_value(self, item_id, column_id):
        query = """
        query ($item_id: ID!, $column_id: String!) {
          items(ids: [$item_id]) {
            id
            name
            updated_at
            column_values(ids: [$column_id]) {
              id
              text
              value
              type
            }
          }
        }
        """
        data = self.graphql(
            query,
            {
                "item_id": str(item_id),
                "column_id": str(column_id),
            },
        )
        items = data.get("items", [])
        if not items:
            return None

        col_values = items[0].get("column_values", [])
        if not col_values:
            return None

        return {
            "item_id": items[0].get("id"),
            "item_name": items[0].get("name"),
            "item_updated_at": items[0].get("updated_at"),
            "column": col_values[0],
        }

    def update_item_column_value(self, board_id, item_id, column_id, value):
        as_text = str(value)

        try:
            parsed = json.loads(as_text)
            if isinstance(parsed, (dict, list)):
                query = """
                mutation ($board_id: ID!, $item_id: ID!, $column_id: String!, $value: JSON!) {
                  change_column_value(board_id: $board_id, item_id: $item_id, column_id: $column_id, value: $value) {
                    id
                  }
                }
                """
                data = self.graphql(
                    query,
                    {
                        "board_id": str(board_id),
                        "item_id": str(item_id),
                        "column_id": str(column_id),
                        "value": as_text,
                    },
                )
                return data.get("change_column_value")
        except Exception:
            pass

        query = """
        mutation ($board_id: ID!, $item_id: ID!, $column_id: String!, $value: String!) {
          change_simple_column_value(board_id: $board_id, item_id: $item_id, column_id: $column_id, value: $value) {
            id
          }
        }
        """
        data = self.graphql(
            query,
            {
                "board_id": str(board_id),
                "item_id": str(item_id),
                "column_id": str(column_id),
                "value": as_text,
            },
        )
        return data.get("change_simple_column_value")

    def upload_file_to_item_column(self, item_id, column_id, file_path):
        if not os.path.isfile(file_path):
            raise RuntimeError("File not found: {}".format(file_path))

        item_id_value = str(item_id).strip()
        column_id_value = str(column_id).strip()
        if not item_id_value.isdigit():
            raise RuntimeError("item_id must be numeric: {}".format(item_id))

        column_id_query_value = json.dumps(column_id_value)

        query = """
        mutation ($file: File!) {
          add_file_to_column(item_id: %s, column_id: %s, file: $file) {
            id
          }
        }
        """ % (item_id_value, column_id_query_value)

        variables = {
            "file": None,
        }
        mapping = {"file": ["variables.file"]}

        content_type = "application/octet-stream"
        with open(file_path, "rb") as fd:
            files = {
                "query": (None, query),
                "variables": (None, json.dumps(variables)),
                "map": (None, json.dumps(mapping)),
                "file": (os.path.basename(file_path), fd, content_type),
            }
            response = requests.post(
                self.file_api_url,
                headers={
                    "Authorization": self.api_token,
                    "API-Version": self.api_version,
                },
                files=files,
                timeout=120,
            )

        if response.status_code >= 400:
            raise RuntimeError(
                "Monday API upload HTTP error {}: {}".format(
                    response.status_code, response.text
                )
            )

        body = response.json()
        if body.get("errors"):
            raise RuntimeError("Monday API upload GraphQL error: {}".format(body["errors"]))

        return body.get("data", {}).get("add_file_to_column")

    def add_column_to_board(self, board_id, title, column_type="text", defaults=None):
        query = """
        mutation ($board_id: ID!, $title: String!, $column_type: ColumnType!, $defaults: JSON) {
          create_column(board_id: $board_id, title: $title, column_type: $column_type, defaults: $defaults) {
            id
            title
            type
          }
        }
        """

        parsed_defaults = None
        if defaults:
            if isinstance(defaults, (dict, list)):
                parsed_defaults = json.dumps(defaults)
            else:
                parsed_defaults = str(defaults)

        data = self.graphql(
            query,
            {
                "board_id": str(board_id),
                "title": str(title),
                "column_type": str(column_type).lower(),
                "defaults": parsed_defaults,
            },
        )
        return data.get("create_column")

    def get_board_updated_at(self, board_id):
        query = """
        query ($board_id: ID!) {
          boards(ids: [$board_id]) {
            id
            updated_at
          }
        }
        """
        data = self.graphql(query, {"board_id": str(board_id)})
        boards = data.get("boards", [])
        if not boards:
            return None
        return boards[0].get("updated_at")
