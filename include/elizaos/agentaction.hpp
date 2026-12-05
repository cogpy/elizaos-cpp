#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentaction.hpp>. The authoritative flattened hurdcog API remains
// in ../agentaction.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentaction.hpp"
