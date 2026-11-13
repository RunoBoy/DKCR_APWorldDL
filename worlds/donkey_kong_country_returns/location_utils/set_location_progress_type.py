from __future__ import annotations
from typing import TYPE_CHECKING, Iterable

from BaseClasses import Location

if TYPE_CHECKING:
    from .. import DKCRWorld

def set_location_progress_type(dkcr_world: DKCRWorld):
    locations: Iterable[Location] = dkcr_world.get_locations()

    for location in locations:
        if "Rare Orb" in location.name:
            location.progress_type = Location.progress_type.PRIORITY
        if " Set" in location.name:
            location.progress_type = Location.progress_type.PRIORITY
        if " Bundle" in location.name:
            location.progress_type = Location.progress_type.PRIORITY
        if "[Gold]" or "[Shiny Gold]" in location.name:
            location.progress_type = Location.progress_type.PRIORITY
        if "(Mirror)" in location.name:
            Location.progress_type = Location.progress_type.PRIORITY