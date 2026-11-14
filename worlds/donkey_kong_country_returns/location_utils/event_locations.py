from __future__ import annotations
from typing import TYPE_CHECKING

from BaseClasses import Region, Location, Item
from ..data.constants import LevelName as Ln
from ..item_utils.dkcr_item import DKCRItem
from .dkcr_location import DKCRLocation

if TYPE_CHECKING:
    from ..world import DKCRWorld

def create_events(dkcr_world: DKCRWorld):
    create_event_helper(dkcr_world.get_region(Ln.MUGLYS_MOUND),
        f"{Ln.MUGLYS_MOUND} event",
        "Jungle boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.PINCHIN_PIRATES),
        f"{Ln.PINCHIN_PIRATES} event",
        "Beach boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.RUINED_ROOST),
        f"{Ln.RUINED_ROOST} event",
        "Ruins boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.THE_MOLE_TRAIN),
        f"{Ln.THE_MOLE_TRAIN} event",
        "Cave boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.MANGORUBY_RUN),
        f"{Ln.MANGORUBY_RUN} event",
        "Forest boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.THUGLYS_HIGHRISE),
        f"{Ln.THUGLYS_HIGHRISE} event",
        "Cliff boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.FOGGY_FUMES),
        f"{Ln.FOGGY_FUMES} event",
        "Cleared smog"
    )
    create_event_helper(dkcr_world.get_region(Ln.FEATHER_FIEND),
        f"{Ln.FEATHER_FIEND} event",
        "Factory boss beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.TIKI_TONG_TERROR),
        f"{Ln.TIKI_TONG_TERROR} event",
        "Volcano boss beaten"
    )

    if dkcr_world.options.goal_option.value != 2:
        return

    create_event_helper(dkcr_world.get_region(Ln.PLATFORM_PANIC),
        f"{Ln.PLATFORM_PANIC} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.TUMBLIN_TEMPLE),
        f"{Ln.TUMBLIN_TEMPLE} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.SHIFTY_SMASHERS),
        f"{Ln.SHIFTY_SMASHERS} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.JAGGED_JEWELS),
        f"{Ln.JAGGED_JEWELS} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.BLAST_N_BOUNCE),
        f"{Ln.BLAST_N_BOUNCE} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.PERILOUS_PASSAGE),
        f"{Ln.PERILOUS_PASSAGE} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.TREACHEROUS_TRACK),
        f"{Ln.TREACHEROUS_TRACK} event",
        "K level beaten"
    )
    create_event_helper(dkcr_world.get_region(Ln.FIVE_MONKEY_TRIAL),
        f"{Ln.FIVE_MONKEY_TRIAL} event",
        "K level beaten"
    )

def create_event_helper(region: Region,
        loc_name: str,
        item_name: str,
        loc_type: type[Location] = DKCRLocation,
        item_type: type[Item] = DKCRItem
    ):
        region.add_event(
            location_name=loc_name,
            item_name=item_name,
            location_type=loc_type,
            item_type=item_type
        )