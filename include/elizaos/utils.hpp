#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/utils.hpp>. The authoritative flattened hurdcog API remains
// in ../utils.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../utils.hpp"
