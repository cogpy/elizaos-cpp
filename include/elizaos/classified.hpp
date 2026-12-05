#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/classified.hpp>. The authoritative flattened hurdcog API remains
// in ../classified.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../classified.hpp"
