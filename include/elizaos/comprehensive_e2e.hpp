#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/comprehensive_e2e.hpp>. The authoritative flattened hurdcog API remains
// in ../comprehensive_e2e.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../comprehensive_e2e.hpp"
