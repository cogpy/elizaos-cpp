#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/homework_loop.hpp>. The authoritative flattened hurdcog API remains
// in ../homework_loop.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../homework_loop.hpp"
