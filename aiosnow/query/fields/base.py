from typing import Any, Union

from aiosnow.exceptions import AiosnowException, UnexpectedValue
from aiosnow.query.condition import Condition
from aiosnow.query.operators import BaseOperator

from .utils import serialize_list


class BaseQueryable:
    name = None

    def __eq__(self, other: Any) -> Any:
        return self.equals(other)

    def __ne__(self, other: Any) -> Any:
        return self.not_equals(other)

    def __lt__(self, other: Any) -> Condition:
        return self.less_than(other)

    def __le__(self, other: Any) -> Condition:
        return self.less_or_equals(other)

    def __gt__(self, other: Any) -> Condition:
        return self.greater_than(other)

    def __ge__(self, other: Any) -> Condition:
        return self.greater_or_equals(other)

    def equals(self, other: Any) -> Condition:
        raise NotImplementedError

    def not_equals(self, other: Any) -> Condition:
        raise NotImplementedError

    def less_than(self, other: Any) -> Condition:
        raise NotImplementedError

    def less_or_equals(self, other: Any) -> Condition:
        raise NotImplementedError

    def greater_than(self, other: Any) -> Condition:
        raise NotImplementedError

    def greater_or_equals(self, other: Any) -> Condition:
        raise NotImplementedError


    def in_list(self, values: list) -> Condition:
        """
        Example: impact.in_list([3, 4])

        All records in which the Impact field has one of the values 3 or 4.
        """
        pass

    def not_in_list(self, values: list) -> Condition:
        """
        Example: impact.not_in_list([3, 4])

        All records in which the Impact field does not have one of the values 3 or 4.
        """
        pass

    def is_empty(self) -> Condition:
        """
        All records in which there is no value in the given field
        """
        pass

    def is_populated(self) -> Condition:
        """
        All records in which there is any value in the given field
        """
        pass

    def is_anything(self) -> Condition:
        """
        All records in which the given field is one of the following:
            - any value
            - empty
            - NULL
        """
        pass
