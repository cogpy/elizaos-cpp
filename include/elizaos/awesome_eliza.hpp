#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/awesome_eliza.hpp>. The authoritative flattened hurdcog API remains
// in ../awesome_eliza.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../awesome_eliza.hpp"
