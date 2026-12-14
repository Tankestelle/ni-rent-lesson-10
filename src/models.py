"""
Data models for the apartment management system.
"""

import json
from typing import Dict, List

from pydantic import BaseModel


class Parameters(BaseModel):
    """
    Configuration parameters for the apartment management system.

    Attributes
    ----------
        apartments_json_path (str): Path to apartments JSON file.
        tenants_json_path (str): Path to tenants JSON file.
        transfers_json_path (str): Path to transfers JSON file.
        bills_json_path (str): Path to bills JSON file.
        tenants_blacklist_json_path (str): Path to tenant blacklist JSON file.
        apartment_events_json_path (str): Path to apartment events JSON file.
        max_transfer_pln (float): Maximum allowed positive transfer amount in PLN.
        max_refund_pln (float): Maximum allowed refund magnitude in PLN.

    Example
    -------
        >>> params = Parameters(max_transfer_pln=5000.0)
        >>> params.max_transfer_pln
        5000.0
    """

    apartments_json_path: str = "data/apartments.json"
    tenants_json_path: str = "data/tenants.json"
    transfers_json_path: str = "data/transfers.json"
    bills_json_path: str = "data/bills.json"
    tenants_blacklist_json_path: str = "data/tenants_blacklist.json"
    apartment_events_json_path: str = "data/apartment_events.json"

    max_transfer_pln: float = 4500.0
    max_refund_pln: float = 2500.0


class Room(BaseModel):
    """
    A room model in the apartment.

    Attributes
    ----------
        name (str): Display name of the room.
        area_m2 (float): Room floor area in square meters.

    Example
    -------
        >>> room = Room(name="Bigger Room", area_m2=20.0)
        >>> room.area_m2
        20.0
    """

    name: str
    area_m2: float


class Apartment(BaseModel):
    """
    An apartment model containing details about the apartment and its rooms.

    Attributes
    ----------
        key (str): Unique apartment identifier.
        name (str): Apartment name.
        location (str): Street address or location description.
        area_m2 (float): Total apartment area in square meters.
        rooms (Dict[str, Room]): Dictionary of rooms mapped by room key.

    Example
    -------
        >>> apartments = Apartment.from_json_file("data/apartments.json")
        >>> apartments["apart-polanka"].name
        'Polanka'
    """

    key: str
    name: str
    location: str
    area_m2: float
    rooms: Dict[str, Room]

    @staticmethod
    def from_json_file(file_path: str) -> Dict[str, "Apartment"]:
        """Load apartments from a JSON file and return a dictionary of Apartment instances.

        Args
        ----
            file_path (str): Path to the JSON file containing apartments.

        Returns
        -------
            Dict[str, Apartment]: Mapping from apartment key to Apartment model.

        Example
        -------
            >>> data = Apartment.from_json_file("data/apartments.json")
            >>> "apart-polanka" in data
            True
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, dict), "Expected a dictionary of apartments"
        return {key: Apartment(**apartment) for key, apartment in data.items()}


class Tenant(BaseModel):
    """
    A tenant model in the apartment management system.

    Attributes
    ----------
        name (str): Tenant full name.
        apartment (str): Apartment key associated with the tenant.
        room (str): Room key assigned to the tenant.
        rent_pln (float): Monthly rent amount in PLN.
        deposit_pln (float): Security deposit amount in PLN.
        date_agreement_from (str): Rental agreement start date (YYYY-MM-DD).
        date_agreement_to (str): Rental agreement end date (YYYY-MM-DD).

    Example
    -------
        >>> tenants = Tenant.from_json_file("data/tenants.json")
        >>> tenants["tenant-1"].name
        'Jan Nowak'
    """

    name: str
    apartment: str
    room: str
    rent_pln: float
    deposit_pln: float
    date_agreement_from: str
    date_agreement_to: str

    @staticmethod
    def from_json_file(file_path: str) -> Dict[str, "Tenant"]:
        """Load tenants from a JSON file and return a dictionary of Tenant instances.

        Args
        ----
            file_path (str): Path to the JSON file containing tenants.

        Returns
        -------
            Dict[str, Tenant]: Mapping from tenant key to Tenant model.

        Example
        -------
            >>> tenants = Tenant.from_json_file("data/tenants.json")
            >>> len(tenants)
            3
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, dict), "Expected a dictionary of tenants"
        return {key: Tenant(**tenant) for key, tenant in data.items()}


class TenantBlacklistEntry(BaseModel):
    """
    A blacklist entry for a tenant in the apartment management system.

    Attributes
    ----------
        tenant (str): Name of the blacklisted tenant.
        reason (str): Reason for blacklisting.

    Example
    -------
        >>> entries = TenantBlacklistEntry.from_json_file("data/tenants_blacklist.json")
        >>> entries[0].tenant
        'Jan Nowak'
    """

    tenant: str
    reason: str

    @staticmethod
    def from_json_file(file_path: str) -> List["TenantBlacklistEntry"]:
        """Load tenant blacklist entries from a JSON file.

        Args
        ----
            file_path (str): Path to the JSON file containing blacklist entries.

        Returns
        -------
            List[TenantBlacklistEntry]: List of parsed blacklist entries.

        Example
        -------
            >>> entries = TenantBlacklistEntry.from_json_file("data/tenants_blacklist.json")
            >>> len(entries)
            1
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of blacklist entries"
        return [TenantBlacklistEntry(**entry) for entry in data]


class Transfer(BaseModel):
    """
    A transfer model representing a financial transaction in the apartment management system.

    Attributes
    ----------
        amount_pln (float): Transaction amount in PLN.
        date (str): Transaction date (YYYY-MM-DD).
        settlement_year (int | None): Settlement year assigned to the transfer.
        settlement_month (int | None): Settlement month (1-12) assigned to the transfer.
        tenant (str): Tenant key making the transfer.
        type (str | None): Optional transaction type (for example ``"deposit"``).

    Example
    -------
        >>> transfers = Transfer.from_json_file("data/transfers.json")
        >>> transfers[0].amount_pln
        2500.0
    """

    amount_pln: float
    date: str
    settlement_year: int | None
    settlement_month: int | None
    tenant: str
    type: str | None = None

    @staticmethod
    def from_json_file(file_path: str) -> List["Transfer"]:
        """Load transfers from a JSON file and return a list of Transfer instances.

        Args
        ----
            file_path (str): Path to the JSON file containing transfers.

        Returns
        -------
            List[Transfer]: List of parsed Transfer instances.

        Example
        -------
            >>> transfers = Transfer.from_json_file("data/transfers.json")
            >>> len(transfers)
            3
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of transfers"
        return [Transfer(**transfer) for transfer in data]


class Bill(BaseModel):
    """
    A bill model representing a financial obligation in the apartment management system.

    Attributes
    ----------
        amount_pln (float): Bill amount in PLN.
        date_due (str): Payment due date (YYYY-MM-DD).
        apartment (str): Apartment key to which the bill applies.
        settlement_year (int): Settlement year.
        settlement_month (int): Settlement month (1-12).
        type (str): Bill category (for example ``"rent"``, ``"electricity"``, ``"water"``).

    Example
    -------
        >>> bills = Bill.from_json_file("data/bills.json")
        >>> bills[0].type
        'rent'
    """

    amount_pln: float
    date_due: str
    apartment: str
    settlement_year: int
    settlement_month: int
    type: str

    @staticmethod
    def from_json_file(file_path: str) -> List["Bill"]:
        """Load bills from a JSON file and return a list of Bill instances.

        Args
        ----
            file_path (str): Path to the JSON file containing bills.

        Returns
        -------
            List[Bill]: List of parsed Bill instances.

        Example
        -------
            >>> bills = Bill.from_json_file("data/bills.json")
            >>> len(bills)
            3
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of bills"
        return [Bill(**bill) for bill in data]


class ApartmentSettlement(BaseModel):
    """
    An apartment settlement model representing the financial summary for an apartment
    in a given month and year.

    Attributes
    ----------
        key (str): Settlement identifier.
        apartment (str): Apartment key.
        month (int): Settlement month (1-12).
        year (int): Settlement year.
        total_due_pln (float): Total amount due for the settlement period in PLN.
        total_transfers_pln (float): Total amount transferred in PLN.
        balance_pln (float): Resulting balance in PLN.

    Example
    -------
        >>> s = ApartmentSettlement(
        ...     key="apart-polanka-2025-1",
        ...     apartment="apart-polanka",
        ...     month=1,
        ...     year=2025,
        ...     total_due_pln=910.0,
        ... )
        >>> s.total_due_pln
        910.0
    """

    key: str
    apartment: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class TenantSettlement(BaseModel):
    """
    A tenant settlement model representing the financial summary for a tenant
    in a given month and year.

    Attributes
    ----------
        tenant (str): Tenant name.
        apartment_settlement (str): Related apartment settlement key.
        month (int): Settlement month (1-12).
        year (int): Settlement year.
        total_due_pln (float): Tenant share of the settlement in PLN.
        total_transfers_pln (float): Total transfers paid by the tenant in PLN.
        balance_pln (float): Resulting balance for the tenant in PLN.

    Example
    -------
        >>> ts = TenantSettlement(
        ...     tenant="Jan Nowak",
        ...     apartment_settlement="apart-polanka-2025-1",
        ...     month=1,
        ...     year=2025,
        ...     total_due_pln=303.33,
        ... )
        >>> ts.tenant
        'Jan Nowak'
    """

    tenant: str
    apartment_settlement: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class ApartmentEvent(BaseModel):
    """
    An apartment event model representing an event or issue related to an apartment.

    Attributes
    ----------
        date (str): Event date (YYYY-MM-DD).
        apartment (str): Apartment key where the event occurred.
        amount_pln (float | None): Optional cost associated with the event in PLN.
        tenant (str | None): Optional tenant key linked to the event.
        description (str): Description of the event or issue.
        solved (bool): Whether the issue has been resolved.

    Example
    -------
        >>> events = ApartmentEvent.from_json_file("data/apartment_events.json")
        >>> events[0].amount_pln
        10.0
    """

    date: str
    apartment: str
    amount_pln: float | None = None
    tenant: str | None = None
    description: str
    solved: bool = False

    @staticmethod
    def from_json_file(file_path: str) -> List["ApartmentEvent"]:
        """Load apartment events from a JSON file.

        Args
        ----
            file_path (str): Path to the JSON file containing apartment events.

        Returns
        -------
            List[ApartmentEvent]: List of parsed ApartmentEvent instances.

        Example
        -------
            >>> events = ApartmentEvent.from_json_file("data/apartment_events.json")
            >>> len(events)
            3
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of apartment events"
        return [ApartmentEvent(**event) for event in data]
