#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/autonomous_starter.hpp>. The authoritative flattened hurdcog API remains
// in ../autonomous_starter.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../autonomous_starter.hpp"
