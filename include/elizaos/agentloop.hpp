#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentloop.hpp>. The authoritative flattened hurdcog API remains
// in ../agentloop.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentloop.hpp"
