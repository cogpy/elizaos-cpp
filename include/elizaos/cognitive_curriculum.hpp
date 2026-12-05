#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/cognitive_curriculum.hpp>. The authoritative flattened hurdcog API
// remains in ../cognitive_curriculum.hpp; this shim prevents include-order/API
// drift without duplicating declarations.
#include "../cognitive_curriculum.hpp"
