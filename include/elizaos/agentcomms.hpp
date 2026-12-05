#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentcomms.hpp>. The authoritative flattened hurdcog API remains
// in ../agentcomms.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentcomms.hpp"
