#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/mcp_gateway.hpp>. The authoritative flattened hurdcog API remains
// in ../mcp_gateway.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../mcp_gateway.hpp"
