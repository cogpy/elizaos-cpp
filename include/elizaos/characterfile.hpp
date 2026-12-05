#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/characterfile.hpp>. The authoritative flattened hurdcog API remains
// in ../characterfile.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../characterfile.hpp"
