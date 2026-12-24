"""Access rules for Rayman"""

from rule_builder.rules import Has, True_

from .data.names import NAMES

none = True_()

# Powers
has_fist = Has(NAMES["fist"])
has_hang = Has(NAMES["hang"])
has_grappling_fist = Has(NAMES["grappling"])
has_helicopter = Has(NAMES["helicopter"])
has_run = Has(NAMES["run"])

# Special items
has_magic_seed = Has(NAMES["magic_seed"])
has_super_helicopter_potion = Has(NAMES["super_helicopter_potion"])
has_firefly = Has(NAMES["firefly"])

# Level access

### Combine thoses rules with the one above when
### the time comes to add the unlock items
# can_access_pink_plant_wood = True_()
# can_access_anguish_lagoon = Has("Anguish Lagoon Unlock")
# can_access_swamps_of_forgetfulness = Has("The Swamps of Forgetfulness Unlock")
# can_acess_moskito_nest = Has("Moskito's Nest Unlock")

can_access_pink_plant_wood = True_()
can_access_anguish_lagoon = Has(NAMES["ei_ppw_f"])
can_access_swamps_of_forgetfulness = Has(NAMES["ei_al_f"])
can_access_moskito_nest = Has(NAMES["ei_sf_f"])
can_access_bongo_hills = Has(NAMES["ei_sf_f"])
can_access_allegro_presto = Has(NAMES["ei_bhills_f"])
can_access_bongo_heights = Has(NAMES["ei_ap_f"])
can_access_sax_hullaballo = Has(NAMES["ei_bheights_f"])
can_access_twilight_gulch = Has(NAMES["ei_ap_f"])
can_access_the_hard_rocks = Has(NAMES["ei_tg_f"])
can_access_stone_peaks = Has(NAMES["ei_thr_f"])
can_access_eraser_plains = Has(NAMES["ei_sp_f"])
can_access_pencil_pentathlon = Has(NAMES["ei_ep_f"])
can_access_space_mama_crater = Has(NAMES["ei_pp_f"])
can_access_crystal_palace = Has(NAMES["ei_smc_f"])
can_access_eat_at_joe = Has(NAMES["ei_cp_f"])
can_access_skops_stalactites = Has(NAMES["ei_eaj_f"])
can_access_dark_dare = Has(NAMES["ei_goal_reached"])
