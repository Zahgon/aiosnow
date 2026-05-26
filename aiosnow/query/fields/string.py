from aiosnow.query.condition import Condition
from aiosnow.query.operators import StringOperator

from .base import BaseQueryable


class StringQueryable(BaseQueryable):
    def equals(self, value: str) -> Condition:
        """
        Example: short_description.equals("Network storage is unavailable")

        All records in which the Short description says nothing else but "Network storage is unavailable."
        """
        pass

    def not_equals(self, value: str) -> Condition:
        """
        Example: short_description.not_equals("Network storage is unavailable")

        All records in which the value for the Short description field says anything but "Network storage
        is unavailable."
        """
        pass

    def starts_with(self, value: str) -> Condition:
        """
        Example: short_description.starts_with("SAP")

        All records in which the characters "SAP" appear at the beginning of the value for the Short description field.
        """
        pass

    def ends_with(self, value: str) -> Condition:
        """
        Example: short_description.ends_with("outage")

        All records in which the string "outage" appears at the end of the value for the Short description field.
        """
        pass

    def contains(self, value: str) -> Condition:
        """
        Example: short_description.contains("SAP")

        All records in which the characters "SAP" appear anywhere in the value for the Short description field.
        """
        pass

    def not_contains(self, value: str) -> Condition:
        """
        Example: short_description.not_contains("SAP")

        All records in which the characters "SAP" do not appear anywhere in the value for the Short description field.
        """
        pass

    def less_or_equals(self, value: str) -> Condition:
        """
        Example: short_description.less_or_equals("s")

        All records in which the string in the Short description field is one of the following:
            - the first letter is any letter between "a" and "s"
            - the exact value is "s"
        """
        pass

    def greater_or_equals(self, value: str) -> Condition:
        """
        Example: short_description.greater_or_equals("s")

        All records in which the string in the Short description field is one of the following:
            - the first letter is any letter between "s" and "z"
            - the exact value is "s"
        """
        pass

    def between(self, value1: str, value2: str) -> Condition:
        """
        Example: short_description.between("q", "t")

        All records in which the first letter in the Short description field is "q," "r," "s," or "t."
        """
        pass
