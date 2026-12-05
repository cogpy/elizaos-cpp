#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/autofun_idl.hpp>. The authoritative flattened hurdcog API remains
// in ../autofun_idl.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../autofun_idl.hpp"
