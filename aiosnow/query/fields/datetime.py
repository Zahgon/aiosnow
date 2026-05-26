from aiosnow.query.condition import Condition
from aiosnow.query.operators import DateTimeOperator

from .base import BaseQueryable


class DateTimeQueryable(BaseQueryable):
    def on(self, value: str) -> Condition:
        """
        Example: sla_due.on("2019-12-24 02:03:04")

        All records in which the value for the SLA due field matches the given date
        """
        pass

    def not_on(self, value: str) -> Condition:
        """
        Example: sla_due.not_on("2019-12-24 02:03:04")

        All records in which the value for the SLA due field is any other but the given date
        """
        pass

    def before(self, value: str) -> Condition:
        """
        Example: sla_due.before("2019-12-24 02:03:04")

        All records in which the value for the SLA due field is any date previous to the given date.
        """
        pass

    def after(self, value: str) -> Condition:
        """
        Example: sla_due.after("2019-12-24 02:03:04")

        All records in which the value for the SLA due field is any date after the given date.
        """
        pass

    def until(self, value: str) -> Condition:
        """
        Example: sla_due.until("2019-12-24 02:03:04")

        All records in which the value for the SLA due field is one of the following:
            - any date previous to today
            - today
        """
        pass

    def as_of(self, value: str) -> Condition:
        """
        Example: sla_due.as_of("2019-12-24 02:03:04")

        All records in which the date value for the SLA due field is one of the following:
            - today
            - any date after today
        """
        pass

    def between(self, value1: str, value2: str) -> Condition:
        """
        Example:

        All records in which the value for the SLA due field is between the given dates
        """
        pass
