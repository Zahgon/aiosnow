from typing import Any, Dict, Iterable, Tuple, Union

import marshmallow

from aiosnow.exceptions import (
    DeserializationError,
    IncompatiblePayloadField,
    SchemaError,
    SerializationError,
    UnexpectedPayloadType,
    UnknownPayloadField,
)

from .fields.base import BaseField
from .fields.mapped import MappedField
from .nested import Nested


class ModelSchemaMeta(marshmallow.schema.SchemaMeta):
    def __new__(mcs, name: str, bases: tuple, attrs: dict) -> Any:
        fields = attrs["fields"] = {}
        nested_fields = attrs["nested_fields"] = {}
        pks = []

        for k, v in attrs.items():
            if isinstance(v, BaseField):
                if v.is_primary:
                    pks.append(k)

                fields[k] = v
                fields[k].name = k
            elif isinstance(v, ModelSchemaMeta):
                fields[k] = Nested(k, v, allow_none=True, required=False)
                nested_fields.update({k: fields[k]})
            else:
                continue

        if len(pks) == 1:
            attrs["_primary_key"] = pks[0]
        elif len(pks) == 0:
            attrs["_primary_key"] = None
        elif len(pks) > 1:
            raise SchemaError(
                f"Multiple primary keys (is_primary) supplied "
                f"in {name}. Maximum allowed is 1."
            )

        cls = super().__new__(mcs, name, bases, {**attrs, **fields})

        for k, v in fields.items():
            setattr(cls, k, v)

        return cls


class ModelSchema(marshmallow.Schema, metaclass=ModelSchemaMeta):
    fields: Dict
    nested_fields: Dict

    @marshmallow.pre_load
    def _load_response(self, data: Union[list, dict], **_: Any) -> Union[list, dict]:
        """Load response content
        @TODO - move into load()

        Args:
            data: Dictionary of fields to deserialize

        Returns:
            dict(field_name=field_value, ...)
        """
        pass

    def __load_response(self, content: dict) -> Iterable[Tuple[str, str]]:
        """Yields deserialized response content items

        Args:
            content: Response content to deserialize

        Yields: <name>, <value>
        """
        pass

    def __dump_payload(self, payload: dict) -> Iterable[Tuple[str, str]]:
        """Yields serialized payload

        Args:
            payload: Payload to serialize

        Yields: <name>, <value>
        """
        pass



    def dumps(self, obj: dict, *args: Any, many: bool = None, **kwargs: Any) -> str:
        """Dump payload

        Args:
            obj: The object to serialize
            many: Whether to serialize `obj` as a collection. If `None`, the value for `self.many` is used.

        Returns:
            JSON string
        """
        pass
