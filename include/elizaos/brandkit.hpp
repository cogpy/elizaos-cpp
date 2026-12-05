#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/brandkit.hpp>. The authoritative flattened hurdcog API remains
// in ../brandkit.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../brandkit.hpp"
