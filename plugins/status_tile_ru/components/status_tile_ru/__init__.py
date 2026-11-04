"""Status tile: one Home Assistant entity as a state with an icon and a colour. This file stays this short:
smart_display.register_plugin() reads the id, version, tile memory and the screen's texts from the manifest and
translations/ beside this folder (docs/FIRMWARE_API.md)."""
import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import smart_display
from esphome.const import CONF_ID

DEPENDENCIES = ["smart_display"]

status_tile_ns = cg.esphome_ns.namespace("status_tile_ru")
StatusTilePlugin = status_tile_ns.class_("StatusTilePlugin", cg.Component)

CONFIG_SCHEMA = cv.Schema({cv.GenerateID(): cv.declare_id(StatusTilePlugin)}).extend(cv.COMPONENT_SCHEMA)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await smart_display.register_plugin(var, __file__)
