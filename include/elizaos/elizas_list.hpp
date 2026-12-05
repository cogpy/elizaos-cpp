#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/elizas_list.hpp>. The authoritative flattened hurdcog API remains
// in ../elizas_list.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../elizas_list.hpp"
