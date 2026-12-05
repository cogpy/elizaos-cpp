#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentlogger.hpp>. The authoritative flattened hurdcog API remains
// in ../agentlogger.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentlogger.hpp"
