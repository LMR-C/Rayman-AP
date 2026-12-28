import logging
from collections.abc import Collection, Iterable, Mapping

from ..data.address import ADDRESS
from ..data.data import DATA
from ..data.item_id import ITEM_ID
from ..data.location_id import LOCATION_ID
from ..data.offset import OFFSET
from ..data.sizes import SIZES
from ..items import ITEM_ID_TABLE, ItemData
from ..locations import LOCATION_ID_TABLE
from ..utils import Effect
from .effect_strategy import STRATEGIES, rule_for
from .ram_operation import DeltaOperation, MaskOperation, RamOperation, SetOperation

logger = logging.getLogger("OperationBuilder")

RESTORED_ITEM_IDS = frozenset({ITEM_ID["cage"]})

MEDALLION_CAGES: dict[int, range] = {
    # cage counter of the level medallion (+1 per cage) -> ids of the level cages
    ADDRESS["wmi_ppw"] + OFFSET["wmi_nb_cage"]: range(1001, 1007),
    ADDRESS["wmi_al"] + OFFSET["wmi_nb_cage"]: range(1007, 1013),
    ADDRESS["wmi_sf"] + OFFSET["wmi_nb_cage"]: range(1013, 1019),
    ADDRESS["wmi_mn"] + OFFSET["wmi_nb_cage"]: range(1019, 1025),
    ADDRESS["wmi_bhills"] + OFFSET["wmi_nb_cage"]: range(1025, 1031),
    ADDRESS["wmi_ap"] + OFFSET["wmi_nb_cage"]: range(1031, 1037),
    ADDRESS["wmi_bheights"] + OFFSET["wmi_nb_cage"]: range(1037, 1043),
    ADDRESS["wmi_sh"] + OFFSET["wmi_nb_cage"]: range(1043, 1049),
    ADDRESS["wmi_tg"] + OFFSET["wmi_nb_cage"]: range(1049, 1055),
    ADDRESS["wmi_thr"] + OFFSET["wmi_nb_cage"]: range(1055, 1061),
    ADDRESS["wmi_sp"] + OFFSET["wmi_nb_cage"]: range(1061, 1067),
    ADDRESS["wmi_ep"] + OFFSET["wmi_nb_cage"]: range(1067, 1073),
    ADDRESS["wmi_pp"] + OFFSET["wmi_nb_cage"]: range(1073, 1079),
    ADDRESS["wmi_smc"] + OFFSET["wmi_nb_cage"]: range(1079, 1085),
    ADDRESS["wmi_cp"] + OFFSET["wmi_nb_cage"]: range(1085, 1091),
    ADDRESS["wmi_eaj"] + OFFSET["wmi_nb_cage"]: range(1091, 1097),
    ADDRESS["wmi_mss"] + OFFSET["wmi_nb_cage"]: range(1097, 1103),
}


def _merge_into(ops: dict[int, RamOperation], new_ops: Iterable[tuple[int, RamOperation]]) -> None:
    """Merge ``new_ops`` into ``ops`` (in place), one operation per address.

    On conflict (see ``RamOperation.merge``), the first operation is kept and an error is logged.
    """
    for address, op in new_ops:
        target_op = ops.get(address)
        if target_op is None:
            ops[address] = op
        else:
            try:
                target_op.merge(op)
            except (TypeError, ValueError) as e:
                logger.error(f"Merging of {op} into {target_op} at {address:#x} failed, keeping the first one: {e}")


def _add_item_operations(
    ops: dict[int, RamOperation],
    items_received: list[int],
    counter_state: int = 0,
    to_ban: Collection[int] = frozenset(),
    delivered_consumables: int = 0,
) -> None:
    """Merge the forward operations of the received items into ``ops`` (in place).

    Args:
        ops: Operations being built, one per address.
        items_received: Ids of all received items, in reception order.
        counter_state: Number of items already applied. Items of an ``apply_once``
            strategy with an index below it are skipped.
        delivered_consumables: Number of items already given, kept on the server. ``apply_once`` items
            with an index below it are skipped even if ``counter_state`` went back to 0, except
            ``RESTORED_ITEM_IDS``.
    """
    for index, item_id in enumerate(items_received):
        item = ITEM_ID_TABLE.get(item_id)
        if item is None:
            logger.warning(f"Unknown id in ITEM_ID_TABLE: {item_id}")
            continue
        strategy = STRATEGIES[item.effect]
        if item_id in to_ban and not strategy.apply_once:
            continue
        applied = counter_state if item_id in RESTORED_ITEM_IDS else max(counter_state, delivered_consumables)
        if strategy.apply_once and index < applied:
            continue
        _merge_into(ops, strategy.forward(item))


def _add_counter_operation(ops: dict[int, RamOperation], items_received: list[int], counter_state: int) -> None:
    """Write the number of applied items to the game's RAM, in the same write as the items. Never goes backwards."""
    if len(items_received) > counter_state:
        _merge_into(
            ops, [(ADDRESS["item_counter"], SetOperation(size=SIZES["item_counter"], value=len(items_received)))]
        )


def _add_location_reverse_operations(ops: dict[int, RamOperation], to_reverse: set[int]) -> None:
    """Merge the reverse of each location's vanilla item into ``ops`` (in place).

    Cancels what the game gave when the location was checked (e.g. -1 life for a life status),
    so the player only keeps what Archipelago sends. Locations without vanilla item are ignored.

    Args:
        ops: Operations being built, one per address.
        to_reverse: Ids of the locations to reverse. Must only contain locations detected in game
            and not yet checked on the server (built by the client from ``missing_locations``),
            each one passed once.
    """
    for loc_id in to_reverse:
        loc = LOCATION_ID_TABLE.get(loc_id)
        if loc is None:
            logger.warning(f"Unknown id in LOCATION_ID_TABLE: {loc_id}")
            continue
        item_id = loc.vanilla_item
        if item_id is None:
            continue
        item = ITEM_ID_TABLE.get(item_id)
        if item is None:
            logger.warning(f"Unknown id in ITEM_ID_TABLE: {item_id}")
            continue
        strategy = STRATEGIES[item.effect]
        _merge_into(ops, strategy.reverse(item))


def _add_location_resync_operations(ops: dict[int, RamOperation], checked_ids: set[int], location_skip: set[int]) -> None:
    """Merge into ``ops`` (in place) the operations setting the flag of every checked location.

    Keeps the game in sync with the server: a location checked on the server stays collected
    in game (e.g. after a restart without saving). Idempotent, safe to run on every tick.

    Args:
        ops: Operations being built, one per address.
        checked_ids: Ids of the locations already checked on the server (``ctx.checked_locations``).
        location_skip: Ids of the locations to skip during the resync process.
    """
    for loc_id in checked_ids:
        loc = LOCATION_ID_TABLE.get(loc_id)
        if loc is None:
            continue
        vanilla = ITEM_ID_TABLE.get(loc.vanilla_item) if loc.vanilla_item is not None else None
        if vanilla is not None and vanilla.effect is Effect.BIT:
            continue  # Betilla: the flag IS the power bit, setting it would give the power

        # Unlock levels medalion if level has been completed and the default mechanism don't unlock it
        if loc_id == LOCATION_ID["ppw_f"]:
            _merge_into(
                ops,
                [
                    (ADDRESS["wmi_first_save"]+OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    # (ADDRESS["wmi_al"] + OFFSET["wmi_is_unlocked"], MaskOperation(1, clear_mask=DATA["level_unlocked_flag"])),
                ],
            )
        if loc_id == LOCATION_ID["al_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_sf"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_bhills"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_bhills"] + OFFSET["wmi_x_pos"], SetOperation(2, DATA["wmi_bhills_x_pos"])),
                    (ADDRESS["wmi_bhills"] + OFFSET["wmi_y_pos"], SetOperation(2, DATA["wmi_bhills_y_pos"])),
                ],
            )
        # if loc_id == LOCATION_ID["sf_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_mn"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ],
        #     )
        if loc_id == LOCATION_ID["bhills_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_ap"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_second_save"]+OFFSET["wmi_is_unlocked"], SetOperation(1,DATA["level_unlocked_flag"])),
                ],
            )
        if loc_id == LOCATION_ID["ap_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_bheights"]+OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_tg"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                ]
            )
        if loc_id == LOCATION_ID["bheights_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_sh"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_third_save"]+OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                ]
            )
        # if loc_id == LOCATION_ID["tg_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_thr"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ]
        #     )
        if loc_id == LOCATION_ID["thr_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_sp"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_fourth_save"]+OFFSET["wmi_is_unlocked"],SetOperation(1, DATA["level_unlocked_flag"])),
                ]
            )
        # if loc_id == LOCATION_ID["sp_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_ep"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ]
        #     )
        # if loc_id == LOCATION_ID["ep_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_pp"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ]
        #     )
        # if loc_id == LOCATION_ID["pp_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_smc"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ]
        #     )
        if loc_id == LOCATION_ID["smc_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_cp"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_fifth_save"]+OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                ]
            )
        # if loc_id == LOCATION_ID["cp_f"]:
        #     _merge_into(
        #         ops,
        #         [
        #             (ADDRESS["wmi_eaj"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
        #         ]
        #     )
        if loc_id == LOCATION_ID["eaj_f"]:
            _merge_into(
                ops,
                [
                    # (ADDRESS["wmi_mss"] + OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                    (ADDRESS["wmi_sixth_save"]+OFFSET["wmi_is_unlocked"], SetOperation(1, DATA["level_unlocked_flag"])),
                ]
            )


        if loc_id not in location_skip:
            _merge_into(ops, [(loc.address, MaskOperation(size=loc.size.value, set_mask=loc.mask))])

    # Cages on the medallions: a Set (+1 per checked cage), not a Delta, so every tick writes the same value
    for address, cage_ids in MEDALLION_CAGES.items():
        checked_cages = sum(1 for loc_id in cage_ids if loc_id in checked_ids)
        if checked_cages:
            _merge_into(ops, [(address, SetOperation(1, checked_cages))])


def _event_bit_item(item_id: int, reason: str) -> ItemData | None:
    item = ITEM_ID_TABLE.get(item_id)
    if item is None:
        logger.warning(f"Unknown id in ITEM_ID_TABLE: {item_id}")
        return None
    if item.effect is not Effect.BIT:
        logger.warning(f"Forbidden id for BIT only: {item_id}")
        return None
    return item


def _add_event_operations(ops: dict[int, RamOperation], to_apply: Collection[int], to_remove: Collection[int]) -> None:
    """Bits forced by the tick plan, independently of items_received. BIT only."""
    for item_id in to_apply:
        if item := _event_bit_item(item_id, "apply"):
            _merge_into(ops, STRATEGIES[item.effect].forward(item))
    for item_id in to_remove:
        if item := _event_bit_item(item_id, "removal"):
            _merge_into(ops, STRATEGIES[item.effect].reverse(item))


def _resolve_dynamic_caps(ops: dict[int, RamOperation], ram_values: Mapping[int, int]) -> None:
    """Set the cap of every delta whose rule has ``cap_from``, from the max of this tick (in place).

    Runs once, after every merge, so deltas are summed before being capped. A Set pending on the
    max address (Big Power in the same tick) wins over the value read, which is still the old max.
    """
    for address, op in ops.items():
        cap_from = rule_for(address).cap_from
        if cap_from is None or not isinstance(op, DeltaOperation):
            continue
        pending = ops.get(cap_from)
        if isinstance(pending, SetOperation):
            op.cap = pending.value
        elif cap_from in ram_values:
            op.cap = ram_values[cap_from]
        else:
            logger.warning(f"No value for the cap of {address:#x} (from {cap_from:#x}), left unbounded")


def build_ram_operations(
    items_received: list[int],
    counter_state: int,
    checked_ids: set[int],
    to_reverse: set[int],
    to_ban: Collection[int] = frozenset(),
    to_apply: Collection[int] = frozenset(),
    to_remove: Collection[int] = frozenset(),
    raw_ops: Collection[tuple[int, RamOperation]] = (),
    location_skip: Collection[int] = frozenset(),
    delivered_consumables: int = 0,
    ram_values: Mapping[int, int] | None = None,
) -> dict[int, RamOperation]:
    """Build every RAM operation of a tick, merged by address.

    Args:
        items_received: Ids of all received items, in reception order.
        counter_state: Number of items already applied, read in the game's RAM at ``ITEM_COUNTER_ADDRESS``
            (0x1F9C52). See ``_add_item_operations``; rewritten by ``_add_counter_operation``.
        checked_ids: Ids of the locations already checked on the server.
        to_reverse: Ids of the locations whose vanilla item must be reversed.
        raw_ops: Ready-made (address, operation) pairs from the tick plan, not tied to an item or a location.
        location_skip: Ids of the locations to skip during the resync process.
        delivered_consumables: Number of items whose consumables were already given (see ``_add_item_operations``).
        ram_values: Values already read this tick, by address (``STATE_READS``). Gives the dynamic caps
            (e.g. max HP), see ``_resolve_dynamic_caps``.

    Returns:
        One operation per address, ready to be read, applied and written by the client.
    """
    ops: dict[int, RamOperation] = {}
    _add_item_operations(ops, items_received, counter_state, to_ban, delivered_consumables)
    _add_counter_operation(ops, items_received, counter_state)
    _add_event_operations(ops, to_apply, to_remove)
    _merge_into(ops, raw_ops)
    _add_location_resync_operations(ops, checked_ids, location_skip)
    _add_location_reverse_operations(ops, to_reverse)
    _resolve_dynamic_caps(ops, ram_values or {})

    return ops
