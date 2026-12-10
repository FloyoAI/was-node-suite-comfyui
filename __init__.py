from .WAS_Node_Suite import NODE_CLASS_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS']


# Floyo: these nodes are blocked on Floyo, so they are left out of this pack's node list.
_FLOYO_DISABLED_NODES = (
    "Create Grid Image",
    "Create Morph Image from Path",
    "Export API",
    "Image Load",
    "Image Send HTTP",
    "Load Cache",
    "Save Text File",
    "Text File History Loader",
    "Text Load Line From File",
)
for _floyo_mappings in (globals().get("NODE_CLASS_MAPPINGS"), globals().get("NODE_DISPLAY_NAME_MAPPINGS")):
    if isinstance(_floyo_mappings, dict):
        for _floyo_node in _FLOYO_DISABLED_NODES:
            _floyo_mappings.pop(_floyo_node, None)
