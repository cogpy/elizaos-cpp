#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/agentbrowser.hpp>. The authoritative flattened hurdcog API remains
// in ../agentbrowser.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../agentbrowser.hpp"
