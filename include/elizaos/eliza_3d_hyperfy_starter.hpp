#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/eliza_3d_hyperfy_starter.hpp>. The authoritative flattened hurdcog API remains
// in ../eliza_3d_hyperfy_starter.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../eliza_3d_hyperfy_starter.hpp"
