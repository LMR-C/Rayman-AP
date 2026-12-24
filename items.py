from dataclasses import dataclass

from BaseClasses import Item, ItemClassification

from .data.address import ADDRESS
from .data.item_id import ITEM_ID
from .data.masks import MASKS
from .data.names import NAMES
from .options import RaymanGameOptions
from .utils import BlockSize, Effect


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    address: int | tuple[int, ...]  # one address, or several (e.g. Big Power: HP and max HP)
    size: BlockSize
    mask: int | None  # None: not a bit item
    count: int | None  # None: no fixed count (filler / trap)
    effect: Effect
    classification: ItemClassification
    value: int | None = 0


class RaymanItem(Item):
    game = "Rayman"


def get_item_table(options: RaymanGameOptions | None = None) -> tuple[ItemData, ...]:
    is_life_sanity = options is not None and options.include_life_status_in_location.value
    is_magician_sanity = options is not None and options.include_magician_challenges_in_location.value

    is_magic_seed = options is not None and options.magic_seed_as_item.value
    is_super_helicopter_potion = options is not None and options.super_helicopter_potion_as_item.value
    is_firefly = options is not None and options.firefly_as_item.value

    number_of_required_cage = options.number_of_required_cage.value if options is not None else None

    return (
        # Powers
        ItemData(
            id=ITEM_ID["fist"],
            name=NAMES["fist"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["fist"],
            count=1,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["hang"],
            name=NAMES["hang"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["hang"],
            count=1,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["grappling"],
            name=NAMES["grappling"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["grappling"],
            count=1,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["helicopter"],
            name=NAMES["helicopter"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["helicopter"],
            count=1,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["run"],
            name=NAMES["run"],
            address=ADDRESS["ray_evts_2"],
            size=BlockSize.BYTE,
            mask=MASKS["run"],
            count=1,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        # Level Unlock
        # ItemData(5001, "Anguish Lagoon Unlock", (0x1C3378), BlockSize.BYTE, None, 1, Effect.SET_VALUE, ItemClassification.progression, 3),  # noqa: E501
        # ItemData(5002, "The Swamps of Forgetfulness Unlock", (0x1C3384), BlockSize.BYTE, None, 1, Effect.SET_VALUE, ItemClassification.progression, 3),  # noqa: E501
        # ItemData(5003, "Moskito's Nest Unlock", (0x1C33A0), BlockSize.BYTE, None, 1, Effect.SET_VALUE, ItemClassification.progression, 3),  # noqa: E501
        # Special items
        ItemData(
            id=ITEM_ID["magic_seed"],
            name=NAMES["magic_seed"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["magic_seed"],
            count=1 if is_magic_seed else 0,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["super_helicopter_potion"],
            name=NAMES["super_helicopter_potion"],
            address=ADDRESS["ray_evts_1"],
            size=BlockSize.BYTE,
            mask=MASKS["super_helicopter_potion"],
            count=1 if is_super_helicopter_potion else 0,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["firefly"],
            name=NAMES["firefly"],
            address=ADDRESS["ray_evts_2"],
            size=BlockSize.BYTE,
            mask=MASKS["firefly"],
            count=1 if is_firefly else 0,
            effect=Effect.BIT,
            classification=ItemClassification.progression,
            value=None,
        ),
        # Key items
        ItemData(
            id=ITEM_ID["cage"],
            name=NAMES["cage"],
            address=ADDRESS["cage_global_counter"],
            size=BlockSize.BYTE,
            mask=None,
            count=number_of_required_cage,
            effect=Effect.COUNTER,
            # classification=(ItemClassification.progression | ItemClassification.deprioritized),
            classification=ItemClassification.progression,
            value=1,
        ),
        # Filler item
        ItemData(
            id=ITEM_ID["simple_power"],
            name=NAMES["simple_power"],
            address=ADDRESS["current_hp"],
            size=BlockSize.BYTE,
            mask=None,
            count=None,
            effect=Effect.COUNTER,
            classification=ItemClassification.filler,
            value=1,
        ),
        ItemData(
            id=ITEM_ID["double_power"],
            name=NAMES["double_power"],
            address=ADDRESS["current_hp"],
            size=BlockSize.BYTE,
            mask=None,
            count=None,
            effect=Effect.COUNTER,
            classification=ItemClassification.filler,
            value=2,
        ),
        ItemData(
            id=ITEM_ID["big_power"],
            name=NAMES["big_power"],
            address=(ADDRESS["current_hp"], ADDRESS["max_hp"]),
            size=BlockSize.BYTE,
            mask=None,
            count=None,
            effect=Effect.RAISE_MAX,
            classification=ItemClassification.filler,
            value=4,
        ),  # HP stored minus 1: 4 = 5 HP
        ItemData(
            id=ITEM_ID["life_statue"],
            name=NAMES["life_statue"],
            address=ADDRESS["life_counter"],
            size=BlockSize.BYTE,
            mask=None,
            count=(60 if is_life_sanity else 0) + (11 if is_magician_sanity else 0),
            effect=Effect.COUNTER,
            classification=ItemClassification.filler,
            value=1,
        ),
        ItemData(
            id=ITEM_ID["5_tings"],
            name=NAMES["5_tings"],
            address=ADDRESS["tings_counter"],
            size=BlockSize.BYTE,
            mask=None,
            count=None,
            effect=Effect.COUNTER,
            classification=ItemClassification.filler,
            value=5,
        ),
        # Traps item
        ItemData(
            id=ITEM_ID["reversed_controls"],
            name=NAMES["reversed_controls"],
            address=ADDRESS["ray_evts_2"],
            size=BlockSize.BYTE,
            mask=MASKS["reversed_controls"],
            count=None,
            effect=Effect.NONE,
            classification=ItemClassification.trap,
            value=None,
        ),
        ItemData(
            id=ITEM_ID["forced_run"],
            name=NAMES["forced_run"],
            address=ADDRESS["ray_evts_2"],
            size=BlockSize.BYTE,
            mask=MASKS["forced_run"],
            count=None,
            effect=Effect.NONE,
            classification=ItemClassification.trap,
            value=None,
        ),
    )


ITEM_NAME_TABLE = {item.name: item for item in get_item_table()}
ITEM_ID_TABLE = {item.id: item for item in get_item_table()}
# Needed for AP
ITEM_NAME_TO_ID = {item.name: item.id for item in get_item_table()}

TRAP_ITEMS = {"Reversed controls", "Forced Run"}
