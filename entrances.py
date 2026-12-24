from dataclasses import dataclass

from rule_builder.rules import Rule

from . import rules
from .data.names import NAMES
from .options import Difficulty, RaymanGameOptions


@dataclass(frozen=True)
class EntranceData:
    name: str
    from_region: str
    to_region: str
    rule: Rule


def get_entrance_table(options: RaymanGameOptions) -> tuple[EntranceData, ...]:
    is_difficulty_normal = options.difficulty.value == Difficulty.option_normal
    is_magic_seed = options.magic_seed_as_item.value

    return (
        # Level entrances from worldmap
        EntranceData(name="worldmap_to_ppw_s1", from_region=NAMES["map"], to_region=NAMES["ppw_s1"], rule=rules.none),
        EntranceData(
            name="worldmap_to_al_s1",
            from_region=NAMES["map"],
            to_region=NAMES["al_s1"],
            rule=rules.can_access_anguish_lagoon,
        ),
        EntranceData(
            name="worldmmap_to_sf_s1",
            from_region=NAMES["map"],
            to_region=NAMES["sf_s1"],
            rule=rules.can_access_swamps_of_forgetfulness,
        ),
        EntranceData(
            name="worldmap_to_mn_s1",
            from_region=NAMES["map"],
            to_region=NAMES["mn_s1"],
            rule=rules.can_access_moskito_nest,
        ),
        EntranceData(
            name="worldmap_to_bhills_s1",
            from_region=NAMES["map"],
            to_region=NAMES["bhills_s1"],
            rule=rules.can_access_bongo_hills,
        ),
        EntranceData(
            name="worldmap_to_ap_s1",
            from_region=NAMES["map"],
            to_region=NAMES["ap_s1"],
            rule=rules.can_access_allegro_presto,
        ),
        EntranceData(
            name="worldmap_to_bheights_s1",
            from_region=NAMES["map"],
            to_region=NAMES["bheights_s1"],
            rule=rules.can_access_bongo_heights,
        ),
        EntranceData(
            name="worldmap_to_sh_s1",
            from_region=NAMES["map"],
            to_region=NAMES["sh_s1"],
            rule=rules.can_access_sax_hullaballo,
        ),
        EntranceData(
            name="worldmap_to_tg_s1",
            from_region=NAMES["map"],
            to_region=NAMES["tg_s1"],
            rule=rules.can_access_twilight_gulch,
        ),
        EntranceData(
            name="worldmap_to_thr_s1",
            from_region=NAMES["map"],
            to_region=NAMES["thr_s1"],
            rule=rules.can_access_the_hard_rocks,
        ),
        EntranceData(
            name="worldmap_to_sp_s1",
            from_region=NAMES["map"],
            to_region=NAMES["sp_s1"],
            rule=rules.can_access_stone_peaks,
        ),
        EntranceData(
            name="worldmap_to_ep_s1",
            from_region=NAMES["map"],
            to_region=NAMES["ep_s1"],
            rule=rules.can_access_eraser_plains,
        ),
        EntranceData(
            name="worldmap_to_pp_s1",
            from_region=NAMES["map"],
            to_region=NAMES["pp_s1"],
            rule=rules.can_access_pencil_pentathlon,
        ),
        EntranceData(
            name="worldmap_to_smc_s1",
            from_region=NAMES["map"],
            to_region=NAMES["smc_s1"],
            rule=rules.can_access_space_mama_crater,
        ),
        EntranceData(
            name="worldmap_to_cp_s1",
            from_region=NAMES["map"],
            to_region=NAMES["cp_s1"],
            rule=rules.can_access_crystal_palace,
        ),
        EntranceData(
            name="worldmap_to_eaj_s1",
            from_region=NAMES["map"],
            to_region=NAMES["eaj_s1"],
            rule=rules.can_access_eat_at_joe,
        ),
        EntranceData(
            name="worldmap_to_mss_s1",
            from_region=NAMES["map"],
            to_region=NAMES["mss_s1"],
            rule=rules.can_access_skops_stalactites,
        ),
        EntranceData(
            name="worldmap_to_dd_s1",
            from_region=NAMES["map"],
            to_region=NAMES["dd_s1"],
            rule=rules.can_access_dark_dare,
        ),
        # Back to worldmap from back signs
        EntranceData(name="ppw_s1_to_worldmap", from_region=NAMES["ppw_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="al_s1_to_worldmap", from_region=NAMES["al_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(
            name="sf_s1_to_worldmap",
            from_region=NAMES["sf_s1"],
            to_region=NAMES["map"],
            rule=rules.none,
        ),
        EntranceData(name="mn_s1_to_worldmap", from_region=NAMES["mn_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(
            name="bhills_s1_to_worldmap", from_region=NAMES["bhills_s1"], to_region=NAMES["map"], rule=rules.none
        ),
        EntranceData(name="ap_s1_to_worldmap", from_region=NAMES["ap_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(
            name="bheights_s1_to_worldmap", from_region=NAMES["bheights_s1"], to_region=NAMES["map"], rule=rules.none
        ),
        EntranceData(name="sh_s1_to_worldmap", from_region=NAMES["sh_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="tg_s1_to_worldmap", from_region=NAMES["tg_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="thr_s1_to_worldmap", from_region=NAMES["thr_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="sp_s1_to_worldmap", from_region=NAMES["sp_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="ep_s1_to_worldmap", from_region=NAMES["ep_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="pp_s1_to_worldmap", from_region=NAMES["pp_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="smc_s1_to_worldmap", from_region=NAMES["smc_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="cp_s1_to_worldmap", from_region=NAMES["cp_s1"], to_region=NAMES["map"], rule=rules.none),
        EntranceData(name="eaj_s1_to_worldmap", from_region=NAMES["eaj_s1"], to_region=NAMES["map"], rule=rules.none),
        # Pink Plant Wood
        EntranceData(
            name="ppw_s1_to_ppw_s2",
            from_region=NAMES["ppw_s1"],
            to_region=NAMES["ppw_s2"],
            rule=rules.none,
        ),
        EntranceData(
            name="ppw_s2_to_ppw_b",
            from_region=NAMES["ppw_s2"],
            to_region=NAMES["ppw_b"],
            rule=rules.none,
        ),
        EntranceData(
            name="ppw_b_to_ppw_s3",
            from_region=NAMES["ppw_b"],
            to_region=NAMES["ppw_s3"],
            rule=rules.none,
        ),
        EntranceData(
            name="ppw_s3_to_worldmap",
            from_region=NAMES["ppw_s3"],
            to_region=NAMES["map"],
            rule=rules.has_fist if is_difficulty_normal else rules.none,
        ),
        # Anguish Lagoon
        EntranceData(
            name="al_s1_to_al_s2",
            from_region=NAMES["al_s1"],
            to_region=NAMES["al_s2"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="al_s2_to_al_s3",
            from_region=NAMES["al_s2"],
            to_region=NAMES["al_s3"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="al_s3_to_al_b",
            from_region=NAMES["al_s3"],
            to_region=NAMES["al_b"],
            rule=rules.none,
        ),
        EntranceData(
            name="al_b_to_worldmap",
            from_region=NAMES["al_b"],
            to_region=NAMES["map"],
            rule=rules.none,
        ),
        # The Swamps of Forgetfullness
        EntranceData(
            name="sf_s1_to_sf_s2",
            from_region=NAMES["sf_s1"],
            to_region=NAMES["sf_s2"],
            rule=(rules.has_magic_seed & rules.has_fist if is_magic_seed else rules.has_fist)
            if is_difficulty_normal
            else (rules.has_magic_seed if is_magic_seed else rules.none),
        ),
        EntranceData(
            name="sf_s2_to_sf_s3",
            from_region=NAMES["sf_s2"],
            to_region=NAMES["sf_s3"],
            rule=rules.has_fist if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="sf_s3_to_worlmap",
            from_region=NAMES["sf_s3"],
            to_region=NAMES["map"],
            rule=rules.has_fist,
        ),
        # Moskito's Nest
        EntranceData(
            name="mn_s1_to_mn_s2",
            from_region=NAMES["mn_s1"],
            to_region=NAMES["mn_s2"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="mn_s2_to_mn_s3",
            from_region=NAMES["mn_s2"],
            to_region=NAMES["mn_s3"],
            rule=rules.none,
        ),
        EntranceData(
            name="mn_s3_to_mn_s4",
            from_region=NAMES["mn_s3"],
            to_region=NAMES["mn_s4"],
            rule=rules.none,
        ),
        EntranceData(
            name="mn_s4_to_mn_s5",
            from_region=NAMES["mn_s4"],
            to_region=NAMES["mn_s5"],
            rule=rules.none,
        ),
        EntranceData(
            name="mn_s5_to_mn_b",
            from_region=NAMES["mn_s5"],
            to_region=NAMES["mn_b"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="mn_b_to_worldmap",
            from_region=NAMES["mn_b"],
            to_region=NAMES["map"],
            rule=rules.has_fist,
        ),
        # Bongo Hills
        EntranceData(
            name="bhills_s1_to_bhills_s2",
            from_region=NAMES["bhills_s1"],
            to_region=NAMES["bhills_s2"],
            rule=rules.has_hang,
        ),
        EntranceData(
            name="bhills_s2_to_bhills_s3",
            from_region=NAMES["bhills_s2"],
            to_region=NAMES["bhills_s3"],
            rule=rules.has_fist & rules.has_hang if is_difficulty_normal else rules.has_hang,
        ),
        EntranceData(
            name="bhills_s3_to_bhills_s4",
            from_region=NAMES["bhills_s3"],
            to_region=NAMES["bhills_s4"],
            rule=rules.has_hang if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="bhills_s4_to_bhills_s5",
            from_region=NAMES["bhills_s4"],
            to_region=NAMES["bhills_s5"],
            rule=rules.has_fist & rules.has_hang if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="bhills_s5_to_bhills_s6",
            from_region=NAMES["bhills_s5"],
            to_region=NAMES["bhills_s6"],
            rule=rules.has_fist if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="bhills_s6_to_worldmap",
            from_region=NAMES["bhills_s6"],
            to_region=NAMES["map"],
            rule=rules.has_hang,
        ),
        # Allegro Presto
        EntranceData(
            name="ap_s1_to_ap_s2",
            from_region=NAMES["ap_s1"],
            to_region=NAMES["ap_s2"],
            rule=rules.none,
        ),
        EntranceData(
            name="ap_s2_to_ap_s3",
            from_region=NAMES["ap_s2"],
            to_region=NAMES["ap_s3"],
            rule=rules.has_fist if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="ap_s3_to_ap_s4",
            from_region=NAMES["ap_s3"],
            to_region=NAMES["ap_s4"],
            rule=rules.has_hang if is_difficulty_normal else rules.has_fist,
        ),
        EntranceData(
            name="ap_s4_to_ap_b",
            from_region=NAMES["ap_s4"],
            to_region=NAMES["ap_b"],
            rule=rules.none,
        ),
        EntranceData(
            name="ap_b_to_worldmap",
            from_region=NAMES["ap_b"],
            to_region=NAMES["map"],
            rule=rules.none,
        ),
        # Bong Heights
        EntranceData(
            name="bheights_s1_to_bheights_s2",
            from_region=NAMES["bheights_s1"],
            to_region=NAMES["bheights_s2"],
            rule=rules.has_helicopter | (rules.has_hang & rules.has_run),
        ),
        EntranceData(
            name="bheights_s2_to_worldmap",
            from_region=NAMES["bheights_s2"],
            to_region=NAMES["map"],
            rule=rules.has_helicopter | rules.has_run,
        ),
        # Mr.Sax's Hullaballo
        EntranceData(
            name="sh_s1_to_sh_s2",
            from_region=NAMES["sh_s1"],
            to_region=NAMES["sh_s2"],
            rule=rules.has_fist & rules.has_hang & (rules.has_run | rules.has_helicopter)
            if is_difficulty_normal
            else rules.has_fist,
        ),
        EntranceData(
            name="sh_s2_to_sh_s3",
            from_region=NAMES["sh_s2"],
            to_region=NAMES["sh_s3"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="sh_s3_to_worldmap",
            from_region=NAMES["sh_s3"],
            to_region=NAMES["map"],
            rule=rules.has_fist,
        ),
        # Twilight Gulch
        EntranceData(
            name="tg_s1_to_tg_s2",
            from_region=NAMES["tg_s1"],
            to_region=NAMES["tg_s2"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter,
        ),
        EntranceData(
            name="tg_s2_to_worldmap",
            from_region=NAMES["tg_s2"],
            to_region=NAMES["map"],
            rule=rules.has_fist & rules.has_hang & rules.has_helicopter & rules.has_grappling_fist
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist,
        ),
        # The Hard Rocks
        EntranceData(
            name="thr_s1_to_thr_s2",
            from_region=NAMES["thr_s1"],
            to_region=NAMES["thr_s2"],
            rule=rules.has_fist & rules.has_helicopter if is_difficulty_normal else rules.has_fist,
        ),
        EntranceData(
            name="thr_s2_to_thr_s3",
            from_region=NAMES["thr_s2"],
            to_region=NAMES["thr_s3"],
            rule=rules.has_fist & rules.has_hang if is_difficulty_normal else rules.has_hang,
        ),
        EntranceData(
            name="thr_s3_to_worldmap",
            from_region=NAMES["thr_s3"],
            to_region=NAMES["map"],
            rule=rules.has_hang,
        ),
        # Mr.Stone's Peaks
        EntranceData(
            name="sp_s1_to_sp_s2",
            from_region=NAMES["sp_s1"],
            to_region=NAMES["sp_s2"],
            rule=rules.has_fist & rules.has_super_helicopter_potion,
        ),
        EntranceData(
            name="sp_s2_to_sp_s3",
            from_region=NAMES["sp_s2"],
            to_region=NAMES["sp_s3"],
            rule=rules.has_super_helicopter_potion,
        ),
        EntranceData(
            name="sp_s3_to_sp_s4",
            from_region=NAMES["sp_s3"],
            to_region=NAMES["sp_s4"],
            rule=rules.has_hang & (rules.has_helicopter | rules.has_run),
        ),
        EntranceData(
            name="sp_s4_to_sp_s5",
            from_region=NAMES["sp_s4"],
            to_region=NAMES["sp_s5"],
            rule=rules.has_fist & rules.has_hang if is_difficulty_normal else rules.has_hang,
        ),
        EntranceData(
            name="sp_s5_to_sp_b",
            from_region=NAMES["sp_s5"],
            to_region=NAMES["sp_b"],
            rule=rules.has_fist,
        ),
        EntranceData(
            name="sp_b_to_worldmap",
            from_region=NAMES["sp_b"],
            to_region=NAMES["map"],
            rule=rules.has_helicopter,
        ),
        # Eraser Plains
        EntranceData(
            name="ep_s1_to_ep_s2",
            from_region=NAMES["ep_s1"],
            to_region=NAMES["ep_s2"],
            rule=rules.has_fist & rules.has_helicopter if is_difficulty_normal else rules.has_fist,
        ),
        EntranceData(
            name="ep_s2_to_ep_s3",
            from_region=NAMES["ep_s2"],
            to_region=NAMES["ep_s3"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_hang,
        ),
        EntranceData(
            name="ep_s3_to_ep_s4",
            from_region=NAMES["ep_s3"],
            to_region=NAMES["ep_s4"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist & rules.has_helicopter & rules.has_run,
        ),
        EntranceData(
            name="ep_s4_to_worldmap",
            from_region=NAMES["ep_s4"],
            to_region=NAMES["map"],
            rule=rules.has_fist,
        ),
        # Pencil Pentathlon
        EntranceData(
            name="pp_s1_to_pp_s2",
            from_region=NAMES["pp_s1"],
            to_region=NAMES["pp_s2"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist & rules.has_helicopter & rules.has_run
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist & rules.has_run & rules.has_helicopter,
        ),
        EntranceData(
            name="pp_s2_to_pp_s3",
            from_region=NAMES["pp_s2"],
            to_region=NAMES["pp_s3"],
            rule=rules.has_fist & rules.has_super_helicopter_potion
            if is_difficulty_normal
            else rules.has_super_helicopter_potion,
        ),
        EntranceData(
            name="pp_s3_to_worldmap",
            from_region=NAMES["pp_s3"],
            to_region=NAMES["map"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist & rules.has_helicopter
            if is_difficulty_normal
            else rules.has_hang & rules.has_helicopter,
        ),
        # Space Mama's Crater
        EntranceData(
            name="smc_s1_to_smc_s2",
            from_region=NAMES["smc_s1"],
            to_region=NAMES["smc_s2"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist & rules.has_helicopter,
        ),
        EntranceData(
            name="smc_s2_to_smc_s3",
            from_region=NAMES["smc_s2"],
            to_region=NAMES["smc_s3"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist,
        ),
        EntranceData(
            name="smc_s3_to_smc_s4",
            from_region=NAMES["smc_s3"],
            to_region=NAMES["smc_s4"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist
            if is_difficulty_normal
            else rules.has_fist & rules.has_hang,
        ),
        EntranceData(
            name="smc_s4_to_worldmap",
            from_region=NAMES["smc_s4"],
            to_region=NAMES["map"],
            rule=rules.has_fist & rules.has_run if is_difficulty_normal else rules.has_fist,
        ),
        # Crystal Palace
        EntranceData(
            name="cp_s1_to_cp_s2",
            from_region=NAMES["cp_s1"],
            to_region=NAMES["cp_s2"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist,
        ),
        EntranceData(
            name="cp_s2_to_worldmap",
            from_region=NAMES["cp_s2"],
            to_region=NAMES["map"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter & rules.has_hang
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist & rules.has_hang,
        ),
        # Eat At Joe's
        EntranceData(
            name="eaj_s1_to_eaj_s2",
            from_region=NAMES["eaj_s1"],
            to_region=NAMES["eaj_s2"],
            rule=rules.has_fist & rules.has_firefly if is_difficulty_normal else rules.none,
        ),
        EntranceData(
            name="eaj_s2_to_eaj_s3",
            from_region=NAMES["eaj_s2"],
            to_region=NAMES["eaj_s3"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_hang
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist & rules.has_helicopter,
        ),
        EntranceData(
            name="eaj_s3_to_eaj_s4",
            from_region=NAMES["eaj_s3"],
            to_region=NAMES["eaj_s4"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_hang
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist,
        ),
        EntranceData(
            name="eaj_s4_to_eaj_s5",
            from_region=NAMES["eaj_s4"],
            to_region=NAMES["eaj_s5"],
            rule=rules.has_fist & rules.has_grappling_fist,
        ),
        EntranceData(
            name="eaj_s5_to_worldmap",
            from_region=NAMES["eaj_s5"],
            to_region=NAMES["map"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter,
        ),
        # Mr.Skops' Stalactites
        EntranceData(
            name="mss_s1_to_mss_s2",
            from_region=NAMES["mss_s1"],
            to_region=NAMES["mss_s2"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter
            if is_difficulty_normal
            else rules.has_fist & rules.has_grappling_fist,
        ),
        EntranceData(
            name="mss_s2_to_mss_s3",
            from_region=NAMES["mss_s2"],
            to_region=NAMES["mss_s3"],
            rule=rules.has_fist & rules.has_grappling_fist & rules.has_helicopter & rules.has_hang & rules.has_run,
        ),
        EntranceData(
            name="mss_s3_to_worldmap",
            from_region=NAMES["mss_s3"],
            to_region=NAMES["map"],
            rule=rules.has_fist,
        ),
        # Mr.Dark's Dare
        EntranceData(
            name="dd_s1_to_dd_s2",
            from_region=NAMES["dd_s1"],
            to_region=NAMES["dd_s2"],
            rule=rules.none,
        ),
        EntranceData(
            name="dd_s2_to_dd_s3",
            from_region=NAMES["dd_s2"],
            to_region=NAMES["dd_s3"],
            rule=rules.has_fist & rules.has_hang & rules.has_grappling_fist & rules.has_helicopter,
        ),
        EntranceData(
            name="dd_s3_to_dd_s4",
            from_region=NAMES["dd_s3"],
            to_region=NAMES["dd_s4"],
            rule=rules.has_fist & rules.has_hang if is_difficulty_normal else rules.has_hang,
        ),
    )
