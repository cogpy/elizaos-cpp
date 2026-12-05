#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/discrub_ext.hpp>. The authoritative flattened hurdcog API remains
// in ../discrub_ext.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../discrub_ext.hpp"
