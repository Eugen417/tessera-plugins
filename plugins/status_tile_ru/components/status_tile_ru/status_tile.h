#pragma once
#include "esphome/core/component.h"
#include "esphome/components/smart_display/plugin_api.h"

namespace esphome::status_tile_ru {

// The plugin: one tile type, "status", any number of times on a screen, each with its own entity.
class StatusTilePlugin : public Component, public tessera::Plugin {
 public:
  void setup() override;
  float get_setup_priority() const override { return setup_priority::DATA; }
};

}  // namespace esphome::status_tile_ru
