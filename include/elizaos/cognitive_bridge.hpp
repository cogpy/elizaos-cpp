#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/cognitive_bridge.hpp>. The authoritative flattened hurdcog API remains
// in ../cognitive_bridge.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../cognitive_bridge.hpp"
