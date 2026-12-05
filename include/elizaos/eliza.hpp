#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/eliza.hpp>. The authoritative flattened hurdcog API remains
// in ../eliza.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../eliza.hpp"
