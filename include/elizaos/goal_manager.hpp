#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/goal_manager.hpp>. The authoritative flattened hurdcog API remains
// in ../goal_manager.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../goal_manager.hpp"
