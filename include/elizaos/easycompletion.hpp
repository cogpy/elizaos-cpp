#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/easycompletion.hpp>. The authoritative flattened hurdcog API remains
// in ../easycompletion.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../easycompletion.hpp"
