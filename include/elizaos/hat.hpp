#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/hat.hpp>. The authoritative flattened hurdcog API remains
// in ../hat.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../hat.hpp"
