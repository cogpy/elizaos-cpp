#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/types.hpp>. The authoritative flattened hurdcog API remains
// in ../types.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../types.hpp"
