#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/character_json_loader.hpp>. The authoritative flattened hurdcog API
// remains in ../character_json_loader.hpp; this shim prevents include-order/API
// drift without duplicating declarations.
#include "../character_json_loader.hpp"
