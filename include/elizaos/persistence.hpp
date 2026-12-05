#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/persistence.hpp>. The authoritative flattened hurdcog API remains
// in ../persistence.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../persistence.hpp"
