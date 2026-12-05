#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/endocrine.hpp>. The authoritative flattened hurdcog API remains
// in ../endocrine.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../endocrine.hpp"
