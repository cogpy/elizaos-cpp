#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/elizaos.hpp>. The authoritative flattened hurdcog API remains
// in ../elizaos.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../elizaos.hpp"
