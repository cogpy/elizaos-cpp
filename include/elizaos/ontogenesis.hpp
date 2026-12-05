#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/ontogenesis.hpp>. The authoritative flattened hurdcog API remains
// in ../ontogenesis.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../ontogenesis.hpp"
