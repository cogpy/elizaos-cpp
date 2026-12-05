#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/embodiment.hpp>. The authoritative flattened hurdcog API remains
// in ../embodiment.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../embodiment.hpp"
