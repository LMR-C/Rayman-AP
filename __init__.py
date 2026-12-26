from typing import Any

from BaseClasses import Entrance, Item, ItemClassification, Region, Tutorial

from worlds.AutoWorld import WebWorld, World

from . import rayman_client as rayman_client
from . import rules
from .data.location_id import LOCATION_ID
from .data.names import NAMES
from .entrances import get_entrance_table
from .items import ITEM_NAME_TABLE, ITEM_NAME_TO_ID, TRAP_ITEMS, RaymanItem, get_item_table
from .locations import LOCATION_NAME_TO_ID, RaymanLocation, get_location_table
from .options import RaymanGameOptions, rayman_options_groups
from .regions import REGIONS


class RaymanWeb(WebWorld):
    theme = "grass"
    option_groups = rayman_options_groups

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Rayman randomizer connected to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["LMR"],
    )

    location_descriptions = {
        "Boss": "Defeating any boss will grant you an item",
        "Betilla's gift": "In every screen where Betilla appears, she will give you an item",
        "Level completion": """Finishing a level will give you an item. Except for Moskito's Nest,
        Mr.Sax's Hullaballo and Mr.Skops' Stalactites""",
        "Cage": "Breaking a cage will give you an item",
        "Life Statue": "Pick up a life statue grant you an item",
        "Magician challenge": "Finishing a magician challenge will give you an item",
    }

    item_description = {
        NAMES["fist"]: "Allows Rayman to to throw his fist",
        NAMES["hang"]: "Allows Rayman to hang on platforms",
        NAMES["grappling"]: "Allows Rayman to hang to pink lums and to grab distant objects with his fist",
        NAMES["helicopter"]: "Allows Rayman to glide with his hair across large gaps",
        NAMES["run"]: "Allows Rayman to run",
        NAMES["magic_seed"]: "Allows Tarayzan to give the magic seed to Rayman in the The Swamps of Forgetfulness",
        NAMES["super_helicopter_potion"]: """Allows the guitarist to give to Rayman the super helicopter potion in
        Mr.Stone's Peaks""",
        NAMES["firefly"]: "Allows Joe to give to Rayman the firefly in Eat At Joe's",
        NAMES["cage"]: """Adds a cage to the cage counter, allows Rayman to access Mr.Dark's Dare once
        enough cages have been broken""",
        NAMES["simple_power"]: "Give 1 HP to Rayman",
        NAMES["double_power"]: "Give 2 HP to Rayman",
        NAMES["big_power"]: """Restore Rayman's health completely and increase his health bar to 5 points.
        If Rayman loses a life, the effect is cancelled""",
        NAMES["life_statue"]: "Give 1 life to Rayman",
        NAMES["5_tings"]: "Give 5 tings to Rayman",
        NAMES["reversed_controls"]: """The player's controls will be reversed similar to the start of Mr.Dark's Dare 3
        for 60 seconds""",
        NAMES["forced_run"]: "Rayman will be force to run for 5 seconds",
    }

    # TODO: presets
    # options_presets = {
    #     "preset1": {
    #         "option": value,
    #     }
    #     "preset2": {
    #         "option": value,
    #     }
    # }


class RaymanWorld(World):
    game = "Rayman"
    options_dataclass = RaymanGameOptions
    options: RaymanGameOptions
    origin_region_name = "worldmap"
    location_name_to_id = LOCATION_NAME_TO_ID
    item_name_to_id = ITEM_NAME_TO_ID

    def fill_slot_data(self) -> dict[str, Any]:
        return {
            "death_link": self.options.death_link.value,
            "number_of_starting_life": self.options.number_of_starting_life.value,
            "number_of_continue": self.options.number_of_continue.value,
            "number_of_tings_to_get_a_new_life": self.options.number_of_tings_to_get_a_new_life.value,
            "goal": self.options.goal.value,
            "number_of_requiredCages": self.options.number_of_required_cage.value,
            "magic_seed_as_item": self.options.magic_seed_as_item.value,
            "super_helicopter_potion_as_item": self.options.super_helicopter_potion_as_item.value,
            "firefly_as_item": self.options.firefly_as_item.value,
            "include_life_status_in_location": self.options.include_life_status_in_location.value,
            "include_magician_challenges_in_location": self.options.include_magician_challenges_in_location.value,
        }

    def add_level_completion_event(self, location_name: str, region: str, event_name: str) -> None:
        """Create a fictive item to verify if a level has been completed"""

        original_location = self.multiworld.get_location(location_name, self.player)

        parent_region = original_location.parent_region
        assert parent_region is not None, f"{location_name} has no parent region"

        event_location = RaymanLocation(self.player, location_name + " event", parent_region)

        event_item = RaymanItem(event_name + " event item", ItemClassification.progression, None, self.player)

        event_location.place_locked_item(event_item)
        parent_region.locations.append(event_location)

        self.set_rule(event_location, original_location.access_rule)

    def create_goal_event_item(self) -> None:
        region = self.multiworld.get_region(NAMES["map"], self.player)

        event_location = RaymanLocation(self.player, NAMES["el_goal_reached"], region)

        event_item = RaymanItem(NAMES["ei_goal_reached"], ItemClassification.progression, None, self.player)

        event_location.place_locked_item(event_item)

        self.set_rule(
            event_location,
            lambda state: state.has(NAMES["cage"], self.player, self.options.number_of_required_cage.value),
        )

        region.locations.append(event_location)

    def create_victory_event(self) -> None:

        region = self.multiworld.get_region(NAMES["dd_s4"], self.player)

        victory_location = RaymanLocation(self.player, "victory", region)

        victory_item = RaymanItem("victory", ItemClassification.progression, None, self.player)

        victory_location.place_locked_item(victory_item)
        region.locations.append(victory_location)

        # The condition we should use but I didn't get it work
        # self.set_rule(victory_location, lambda state: state.can_reach(NAMES["dark"], "Location", self.player))

        # The condition we use but wich is not the minimal requirements, please help us
        self.set_rule(
            victory_location,
            rules.can_access_dark_dare
            & rules.has_fist
            & rules.has_hang
            & rules.has_grappling_fist
            & rules.has_helicopter
            & (rules.has_magic_seed if self.options.magic_seed_as_item.value else rules.none)
            & (rules.has_super_helicopter_potion if self.options.super_helicopter_potion_as_item.value else rules.none),
        )

        self.multiworld.completion_condition[self.player] = lambda state: state.has("victory", self.player)

    def create_regions(self) -> None:

        # Region creation
        regions = {data.name: Region(data.name, self.player, self.multiworld) for data in REGIONS}
        self.multiworld.regions.extend(regions.values())

        # Location creation
        location_table = get_location_table(self.options)
        for data in location_table:
            if data.region not in regions:
                raise ValueError(f"Unknown region: {data.region} for location: {data.name}")

            # Skip Life Status location if disabled
            if not self.options.include_life_status_in_location.value:
                if data.id >= 4000 and data.id <= 4999:
                    continue

            # Skip Magician challenges location if disabled
            if not self.options.include_magician_challenges_in_location.value:
                if data.id >= 5000 and data.id <= 5999:
                    continue

            # Declare item and add it to its region
            location = RaymanLocation(self.player, data, regions[data.region])
            regions[data.region].locations.append(location)
            self.set_rule(location, data.rule)

            # force telescopic with vanilla locations
            if (
                not self.options.include_life_status_in_location
                and not self.options.include_magician_challenges_in_location
                and data.id == 2001
            ):
                telescopic_fist = self.create_item("Telescopic Fist")
                location.place_locked_item(telescopic_fist)

            # forbid trap item on specific locations
            if (
                (data.id >= 3000 and data.id <= 3999)  # boss
                or (data.id >= 7000 and data.id <= 7999)  # level completion
                or data.id
                in [LOCATION_ID["al_s3_l1"], LOCATION_ID["al_s3_l2"], LOCATION_ID["al_s3_c1"]]  # moskito riding
            ):
                location.item_rule = lambda item: item.name not in TRAP_ITEMS

        # Define level complete events
        self.add_level_completion_event(NAMES["ppw_f"], NAMES["ppw_s3"], NAMES["ppw_f"])
        self.add_level_completion_event(NAMES["al_f"], NAMES["al_b"], NAMES["al_f"])
        self.add_level_completion_event(NAMES["sf_f"], NAMES["sf_s3"], NAMES["sf_f"])
        self.add_level_completion_event(NAMES["bhills_f"], NAMES["bhills_s6"], NAMES["bhills_f"])
        self.add_level_completion_event(NAMES["ap_f"], NAMES["ap_b"], NAMES["ap_f"])
        self.add_level_completion_event(NAMES["bheights_f"], NAMES["bheights_s2"], NAMES["bheights_f"])
        self.add_level_completion_event(NAMES["tg_f"], NAMES["tg_s2"], NAMES["tg_f"])
        self.add_level_completion_event(NAMES["thr_f"], NAMES["thr_s3"], NAMES["thr_f"])
        self.add_level_completion_event(NAMES["sp_f"], NAMES["sp_b"], NAMES["sp_f"])
        self.add_level_completion_event(NAMES["ep_f"], NAMES["ep_s4"], NAMES["ep_f"])
        self.add_level_completion_event(NAMES["pp_f"], NAMES["pp_s3"], NAMES["pp_f"])
        self.add_level_completion_event(NAMES["smc_f"], NAMES["smc_s4"], NAMES["smc_f"])
        self.add_level_completion_event(NAMES["cp_f"], NAMES["cp_s2"], NAMES["cp_f"])
        self.add_level_completion_event(NAMES["eaj_f"], NAMES["eaj_s5"], NAMES["eaj_f"])

        # define the event for the last level accessibility
        self.create_goal_event_item()

        # Entrance creation
        for entrance_data in get_entrance_table(self.options):
            source = regions[entrance_data.from_region]
            target = regions[entrance_data.to_region]

            entrance = Entrance(self.player, entrance_data.name, source)

            source.exits.append(entrance)
            entrance.connect(target)
            self.set_rule(entrance, entrance_data.rule)

        self.create_victory_event()

    def create_item(self, name: str) -> RaymanItem:
        item = ITEM_NAME_TABLE[name]
        return RaymanItem(item.name, item.classification, item.id, self.player)

    def create_filler_pool(self, count: int) -> list[Item]:
        pool: list[Item] = []
        forbidden_trap_location_number: int = 25
        trap_percentage = self.options.trap_fill_percentage.value
        number_of_traps = max(0, round((count - forbidden_trap_location_number) * trap_percentage / 100))
        number_of_fillers = count - number_of_traps

        if trap_percentage > 0:
            traps = [
                (NAMES["reversed_controls"], self.options.reversed_controls_weight.value),
                (NAMES["forced_run"], self.options.forced_run_weight.value),
            ]

            trap_names = [name for name, _ in traps]
            weights = [weight for _, weight in traps]

            if not any(weights):
                raise ValueError(
                    "Rayman: Cannot generate traps because all traps weights are none"
                    "Please increase the weight of at least one trap"
                )

            selected_traps = self.random.choices(trap_names, weights=weights, k=number_of_traps)

            pool.extend(self.create_item(name) for name in selected_traps)

        if number_of_fillers > 0:
            filler_items = [
                (NAMES["simple_power"], self.options.simple_power_weight.value),
                (NAMES["double_power"], self.options.double_power_weight.value),
                (NAMES["big_power"], self.options.big_power_weight.value),
                (NAMES["life_statue"], self.options.life_statue_weight.value),
                (NAMES["5_tings"], self.options.tings_weight.value),
            ]

            filler_names = [name for name, _ in filler_items]
            weights = [weight for _, weight in filler_items]

            if not any(weights):
                raise ValueError(
                    "Rayman: Cannot generate fillers items because all filler items weights are none"
                    "Please increase the weight of at least one filler item"
                )

            selected_fillers = self.random.choices(filler_names, weights=weights, k=number_of_fillers)

            pool.extend(self.create_item(name) for name in selected_fillers)

        self.random.shuffle(pool)
        return pool

    def create_items(self) -> None:
        item_pool: list[Item] = []

        # Key item pool
        for data in get_item_table(self.options):
            if data.classification & (ItemClassification.progression | ItemClassification.useful):
                assert data.count is not None, f"{data.name}: a progression/useful item needs a count"
                if (
                    self.multiworld.get_location("Betilla Gift 1 (fist)", self.player).locked
                    and data.name == "Telescopic Fist"
                ):
                    continue
                item_pool.extend(self.create_item(data.name) for _ in range(data.count))

        # Filler pool
        number_unfilled_locations = len(self.multiworld.get_unfilled_locations(self.player))
        needed_number_filler_items = number_unfilled_locations - len(item_pool)

        if needed_number_filler_items < 0:
            raise ValueError(
                f"Too many items: {len(item_pool)} items for {number_unfilled_locations} available locations"
            )

        item_pool.extend(self.create_filler_pool(needed_number_filler_items))

        self.multiworld.itempool += item_pool
