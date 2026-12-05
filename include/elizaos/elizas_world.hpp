#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/elizas_world.hpp>. The authoritative flattened hurdcog API remains
// in ../elizas_world.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../elizas_world.hpp"
