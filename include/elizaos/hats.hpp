#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/hats.hpp>. The authoritative flattened hurdcog API remains
// in ../hats.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../hats.hpp"
