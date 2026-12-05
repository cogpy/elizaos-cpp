#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/evolutionary.hpp>. The authoritative flattened hurdcog API remains
// in ../evolutionary.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../evolutionary.hpp"
