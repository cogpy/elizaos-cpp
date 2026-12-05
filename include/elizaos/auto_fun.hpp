#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/auto_fun.hpp>. The authoritative flattened hurdcog API remains
// in ../auto_fun.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../auto_fun.hpp"
