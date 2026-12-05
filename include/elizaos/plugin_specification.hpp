#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/plugin_specification.hpp>. The authoritative flattened hurdcog API remains
// in ../plugin_specification.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../plugin_specification.hpp"
