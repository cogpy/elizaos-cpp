#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/core.hpp>. The authoritative flattened hurdcog API remains
// in ../core.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../core.hpp"
