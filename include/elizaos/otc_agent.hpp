#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/otc_agent.hpp>. The authoritative flattened hurdcog API remains
// in ../otc_agent.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../otc_agent.hpp"
