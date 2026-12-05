#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentagenda.hpp>. The authoritative flattened hurdcog API remains
// in ../agentagenda.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentagenda.hpp"
