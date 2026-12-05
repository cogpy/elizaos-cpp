#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/knowledge_helpers.hpp>. The authoritative flattened hurdcog API remains
// in ../knowledge_helpers.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../knowledge_helpers.hpp"
