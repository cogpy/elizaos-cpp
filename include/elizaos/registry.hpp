#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/registry.hpp>. The authoritative flattened hurdcog API remains
// in ../registry.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../registry.hpp"
