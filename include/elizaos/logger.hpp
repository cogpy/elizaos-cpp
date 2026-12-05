#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/logger.hpp>. The authoritative flattened hurdcog API remains
// in ../logger.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../logger.hpp"
